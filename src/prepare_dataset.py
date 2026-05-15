#!/usr/bin/env python3
"""
Ensures data/original/ has at least 10 images with common COCO-style objects.
Strategy: ultralytics built-ins → ultralytics GitHub CDN → COCO val2017 CDN → warn.
"""

import shutil
import urllib.request
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "original"

ULTRALYTICS_GITHUB_IMAGES = [
    ("https://github.com/ultralytics/assets/releases/download/v0.0.0/bus.jpg", "bus.jpg"),
    ("https://github.com/ultralytics/assets/releases/download/v0.0.0/zidane.jpg", "zidane.jpg"),
]

# COCO val2017 image IDs — diverse set of common objects (people, cars, animals, etc.)
COCO_IDS = [
    "000000000139",  # person, umbrella
    "000000000285",  # cats, sofa, remote
    "000000000632",  # person, skateboard
    "000000000724",  # dog, bench
    "000000000776",  # person, bicycle
    "000000001268",  # bus, street
    "000000001532",  # baseball, person
    "000000001584",  # chairs, people
    "000000001675",  # dog
    "000000001761",  # cars, street
    "000000002006",  # person, dining table
    "000000002149",  # cars
    "000000002261",  # person, car
    "000000002473",  # truck, car
    "000000002592",  # motorcycle, person
]
COCO_BASE = "http://images.cocodataset.org/val2017/"


def download_image(url: str, dest: Path, timeout: int = 30) -> bool:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout) as response:
            data = response.read()
        dest.write_bytes(data)
        print(f"    OK: {dest.name}")
        return True
    except Exception as e:
        print(f"    FAIL: {dest.name} ({type(e).__name__})")
        if dest.exists():
            dest.unlink()
        return False


def count_images() -> int:
    exts = ("*.jpg", "*.jpeg", "*.png", "*.JPG", "*.JPEG", "*.PNG")
    return sum(len(list(DATA_DIR.glob(e))) for e in exts)


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    n = count_images()
    if n >= 10:
        print(f"data/original/ already has {n} images. Skipping download.")
        return

    print(f"Found {n} images. Collecting more...")

    # Step 1: copy images bundled with the ultralytics package
    try:
        import ultralytics
        assets_dir = Path(ultralytics.__file__).parent / "assets"
        for img in sorted(assets_dir.glob("*.jpg")):
            dest = DATA_DIR / img.name
            if not dest.exists():
                shutil.copy(img, dest)
                print(f"    Copied from ultralytics assets: {img.name}")
    except Exception as e:
        print(f"    ultralytics assets unavailable: {e}")

    # Step 2: download extra ultralytics GitHub images
    print("\nDownloading from ultralytics GitHub...")
    for url, filename in ULTRALYTICS_GITHUB_IMAGES:
        dest = DATA_DIR / filename
        if not dest.exists():
            download_image(url, dest)

    # Step 3: download COCO val2017 images
    print("\nDownloading COCO val2017 samples...")
    for coco_id in COCO_IDS:
        dest = DATA_DIR / f"coco_{coco_id}.jpg"
        if not dest.exists():
            download_image(f"{COCO_BASE}{coco_id}.jpg", dest)
        if count_images() >= 20:
            break

    n = count_images()
    print(f"\ndata/original/ now contains {n} images.")

    if n == 0:
        raise RuntimeError(
            "No images downloaded. Check internet connection and retry."
        )
    if n < 5:
        print("WARNING: fewer than 5 images — results will have limited variety.")


if __name__ == "__main__":
    main()
