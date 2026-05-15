#!/usr/bin/env python3
"""
Master pipeline: runs all four stages in sequence.
Run from the project root:  python src/run_all.py
"""

import sys
import time
from pathlib import Path

# Allow sibling imports (prepare_dataset, corrupt_images, etc.)
sys.path.insert(0, str(Path(__file__).resolve().parent))

import prepare_dataset
import corrupt_images
import run_yolo
import analyze_results


def step(number: int, name: str, fn):
    sep = "=" * 62
    print(f"\n{sep}")
    print(f"  STEP {number}: {name}")
    print(sep)
    t0 = time.time()
    fn()
    print(f"\n  Completed in {time.time() - t0:.1f}s")


def main():
    print("=" * 62)
    print("  YOLO Robustness Under Image Corruptions — Full Pipeline")
    print("=" * 62)

    step(1, "Prepare dataset",        prepare_dataset.main)
    step(2, "Apply corruptions",      corrupt_images.main)
    step(3, "Run YOLO inference",     run_yolo.main)
    step(4, "Analyze & plot results", analyze_results.main)

    print("\n" + "=" * 62)
    print("  PIPELINE COMPLETE")
    print("=" * 62)
    print("""
Outputs:
  data/original/                    source images
  data/corrupted/<condition>/       corrupted image sets
  results/visuals/<condition>/      annotated detection images
  results/csv/detections.csv        per-image YOLO metrics
  results/csv/summary_by_condition.csv  per-condition averages
  results/plots/                    bar chart figures
""")


if __name__ == "__main__":
    main()
