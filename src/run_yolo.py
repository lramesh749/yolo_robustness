#!/usr/bin/env python3
"""
Runs YOLOv8n on original + all corrupted images.
Saves annotated images to results/visuals/<condition>/
and raw per-image metrics to results/csv/detections.csv.
"""

import cv2
import pandas as pd
from pathlib import Path
from ultralytics import YOLO

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RESULTS_DIR = PROJECT_ROOT / "results"
CSV_DIR = RESULTS_DIR / "csv"
VISUALS_DIR = RESULTS_DIR / "visuals"

CONDITIONS = [
    "original",
    "blur",
    "dark",
    "noise",
    "occlusion",
    "jpeg",
    "rotation_or_resize",
]


def get_image_dir(condition: str) -> Path:
    if condition == "original":
        return DATA_DIR / "original"
    return DATA_DIR / "corrupted" / condition


def collect_images(directory: Path) -> list:
    exts = ("*.jpg", "*.jpeg", "*.png", "*.JPG", "*.JPEG", "*.PNG")
    imgs = []
    for e in exts:
        imgs.extend(directory.glob(e))
    return sorted(set(imgs))


def process_condition(model, condition: str) -> list:
    img_dir = get_image_dir(condition)
    out_dir = VISUALS_DIR / condition
    out_dir.mkdir(parents=True, exist_ok=True)

    images = collect_images(img_dir)
    if not images:
        print(f"  No images found for condition '{condition}'. Skipping.")
        return []

    rows = []
    for img_path in images:
        try:
            result = model(str(img_path), verbose=False)[0]
        except Exception as e:
            print(f"  ERROR on {img_path.name}: {e}")
            continue

        boxes = result.boxes

        if boxes is not None and len(boxes) > 0:
            confs = boxes.conf.cpu().numpy()
            cls_ids = boxes.cls.cpu().numpy().astype(int)
            class_names = [model.names[c] for c in cls_ids]
            num_det = len(confs)
            avg_conf = float(confs.mean())
            max_conf = float(confs.max())
            detected_classes = ";".join(class_names)
            class_confs = ";".join(f"{c:.4f}" for c in confs)
        else:
            num_det = 0
            avg_conf = 0.0
            max_conf = 0.0
            detected_classes = ""
            class_confs = ""

        rows.append({
            "image_name": img_path.name,
            "condition": condition,
            "num_detections": num_det,
            "avg_confidence": round(avg_conf, 4),
            "max_confidence": round(max_conf, 4),
            "detected_classes": detected_classes,
            "class_confidences": class_confs,
        })

        # Save annotated image
        annotated = result.plot()  # returns BGR numpy array
        cv2.imwrite(str(out_dir / img_path.name), annotated)

    if rows:
        avg_det = sum(r["num_detections"] for r in rows) / len(rows)
        avg_conf_mean = sum(r["avg_confidence"] for r in rows) / len(rows)
        print(f"  {condition}: {len(rows)} images | avg_det={avg_det:.2f} | avg_conf={avg_conf_mean:.3f}")

    return rows


def main():
    CSV_DIR.mkdir(parents=True, exist_ok=True)

    print("Loading YOLOv8n (downloads ~6 MB on first run)...")
    model = YOLO("yolov8n.pt")

    all_rows = []
    for condition in CONDITIONS:
        print(f"\n[{condition}]")
        rows = process_condition(model, condition)
        all_rows.extend(rows)

    if not all_rows:
        raise RuntimeError("No detections recorded. Check that images exist.")

    df = pd.DataFrame(all_rows)
    csv_path = CSV_DIR / "detections.csv"
    df.to_csv(csv_path, index=False)

    print(f"\nSaved {len(df)} rows to results/csv/detections.csv")


if __name__ == "__main__":
    main()
