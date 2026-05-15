#!/usr/bin/env python3
"""
Reads every image from data/original/ and saves six corrupted variants
to data/corrupted/<condition>/. All RNG operations are seeded for reproducibility.
"""

import io
import cv2
import numpy as np
from pathlib import Path
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ORIGINAL_DIR = PROJECT_ROOT / "data" / "original"
CORRUPTED_DIR = PROJECT_ROOT / "data" / "corrupted"

RNG = np.random.default_rng(42)  # fixed seed → reproducible occlusion patterns


# ---------------------------------------------------------------------------
# Corruption functions (each takes BGR ndarray, returns BGR ndarray)
# ---------------------------------------------------------------------------

def apply_blur(img: np.ndarray) -> np.ndarray:
    """Strong Gaussian blur: kernel 21×21."""
    return cv2.GaussianBlur(img, (21, 21), 0)


def apply_dark(img: np.ndarray) -> np.ndarray:
    """Reduce brightness to 30% of original."""
    return np.clip(img.astype(np.float32) * 0.3, 0, 255).astype(np.uint8)


def apply_noise(img: np.ndarray) -> np.ndarray:
    """Add Gaussian noise (mean=0, std=25)."""
    noise = RNG.normal(0, 25, img.shape).astype(np.float32)
    return np.clip(img.astype(np.float32) + noise, 0, 255).astype(np.uint8)


def apply_occlusion(img: np.ndarray) -> np.ndarray:
    """Overlay 5 random black rectangles (each ≈10–30% of image dimension)."""
    h, w = img.shape[:2]
    result = img.copy()
    for _ in range(5):
        x1 = int(RNG.integers(0, max(1, int(w * 0.7))))
        y1 = int(RNG.integers(0, max(1, int(h * 0.7))))
        rw = int(RNG.integers(max(1, int(w * 0.1)), max(2, int(w * 0.3))))
        rh = int(RNG.integers(max(1, int(h * 0.1)), max(2, int(h * 0.3))))
        result[y1:min(y1 + rh, h), x1:min(x1 + rw, w)] = 0
    return result


def apply_jpeg(img: np.ndarray) -> np.ndarray:
    """Heavy JPEG compression at quality=10."""
    pil_img = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    buf = io.BytesIO()
    pil_img.save(buf, format="JPEG", quality=10)
    buf.seek(0)
    compressed = Image.open(buf)
    return cv2.cvtColor(np.array(compressed), cv2.COLOR_RGB2BGR)


def apply_rotation(img: np.ndarray) -> np.ndarray:
    """Rotate 30 degrees clockwise with black border fill."""
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), 30, 1.0)
    return cv2.warpAffine(img, M, (w, h), borderValue=(0, 0, 0))


CORRUPTION_FNS = {
    "blur": apply_blur,
    "dark": apply_dark,
    "noise": apply_noise,
    "occlusion": apply_occlusion,
    "jpeg": apply_jpeg,
    "rotation_or_resize": apply_rotation,
}


def collect_images() -> list:
    exts = ("*.jpg", "*.jpeg", "*.png", "*.JPG", "*.JPEG", "*.PNG")
    images = []
    for e in exts:
        images.extend(ORIGINAL_DIR.glob(e))
    return sorted(set(images))


def main():
    images = collect_images()
    if not images:
        raise RuntimeError(
            "No images in data/original/. Run prepare_dataset.py first."
        )
    print(f"Corrupting {len(images)} images across {len(CORRUPTION_FNS)} conditions...\n")

    for condition, fn in CORRUPTION_FNS.items():
        out_dir = CORRUPTED_DIR / condition
        out_dir.mkdir(parents=True, exist_ok=True)
        print(f"  [{condition}]")
        for img_path in images:
            img = cv2.imread(str(img_path))
            if img is None:
                print(f"    SKIP (unreadable): {img_path.name}")
                continue
            corrupted = fn(img)
            cv2.imwrite(str(out_dir / img_path.name), corrupted)
        print(f"    {len(images)} images saved to data/corrupted/{condition}/")

    print("\nCorruption complete.")


if __name__ == "__main__":
    main()
