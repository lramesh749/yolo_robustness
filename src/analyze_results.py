#!/usr/bin/env python3
"""
Reads detections.csv → computes per-condition summary stats → saves plots.
All plots use matplotlib only (no seaborn).
"""

import pandas as pd
import matplotlib
matplotlib.use("Agg")  # headless — no display needed
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CSV_DIR = PROJECT_ROOT / "results" / "csv"
PLOTS_DIR = PROJECT_ROOT / "results" / "plots"

CONDITIONS_ORDER = [
    "original", "blur", "dark", "noise",
    "occlusion", "jpeg", "rotation_or_resize",
]
LABELS = {
    "original": "Original",
    "blur": "Blur",
    "dark": "Dark",
    "noise": "Noise",
    "occlusion": "Occlusion",
    "jpeg": "JPEG",
    "rotation_or_resize": "Rotation",
}
BAR_COLORS = ["#2196F3"] + ["#EF5350"] * 6  # blue for baseline, red for corruptions


def make_bar(ax, labels, values, title, ylabel, fmt=".2f", ylim=None):
    bars = ax.bar(labels, values, color=BAR_COLORS[: len(labels)],
                  edgecolor="black", linewidth=0.6)
    ax.set_title(title, fontsize=13, fontweight="bold", pad=10)
    ax.set_ylabel(ylabel, fontsize=11)
    ax.set_xlabel("Condition", fontsize=11)
    if ylim:
        ax.set_ylim(*ylim)
    for bar, val in zip(bars, values):
        label = f"{val:{fmt}}"
        offset = max(abs(val) * 0.02, 0.01)
        va = "bottom" if val >= 0 else "top"
        y = bar.get_height() if val >= 0 else bar.get_y()
        ax.text(bar.get_x() + bar.get_width() / 2,
                y + (offset if val >= 0 else -offset),
                label, ha="center", va=va, fontsize=8.5)
    ax.axhline(0, color="black", linewidth=0.7, linestyle="--")


def main():
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)

    csv_path = CSV_DIR / "detections.csv"
    if not csv_path.exists():
        raise FileNotFoundError(
            f"detections.csv not found at {csv_path}. Run run_yolo.py first."
        )

    df = pd.read_csv(csv_path)
    print(f"Loaded {len(df)} rows.")

    # ---- summary by condition ----
    summary = (
        df.groupby("condition")
        .agg(
            avg_detections=("num_detections", "mean"),
            avg_confidence=("avg_confidence", "mean"),
            avg_max_confidence=("max_confidence", "mean"),
            n_images=("image_name", "count"),
        )
        .reset_index()
    )

    # add baseline-relative drops
    orig_row = summary.loc[summary["condition"] == "original"].iloc[0]
    orig_det = orig_row["avg_detections"]
    orig_conf = orig_row["avg_confidence"]

    summary["detection_drop"] = orig_det - summary["avg_detections"]
    summary["confidence_drop"] = orig_conf - summary["avg_confidence"]
    summary["detection_drop_pct"] = (
        ((summary["detection_drop"] / orig_det * 100).round(1) if orig_det > 0
         else pd.Series([0.0] * len(summary), index=summary.index))
    )
    summary["confidence_drop_pct"] = (
        ((summary["confidence_drop"] / orig_conf * 100).round(1) if orig_conf > 0
         else pd.Series([0.0] * len(summary), index=summary.index))
    )

    for col in ["avg_detections", "avg_confidence", "avg_max_confidence",
                 "detection_drop", "confidence_drop"]:
        summary[col] = summary[col].round(4)

    order_map = {c: i for i, c in enumerate(CONDITIONS_ORDER)}
    summary = summary.sort_values(
        "condition", key=lambda s: s.map(order_map).fillna(99)
    )

    summary.to_csv(CSV_DIR / "summary_by_condition.csv", index=False)
    print("\nSummary by condition:")
    print(summary.to_string(index=False))

    # ---- pull ordered values for plotting ----
    present = [c for c in CONDITIONS_ORDER if c in summary["condition"].values]
    s = summary.set_index("condition")

    xlabels = [LABELS[c] for c in present]
    det_vals   = [s.loc[c, "avg_detections"]       for c in present]
    conf_vals  = [s.loc[c, "avg_confidence"]        for c in present]
    mconf_vals = [s.loc[c, "avg_max_confidence"]    for c in present]
    det_drop   = [s.loc[c, "detection_drop_pct"]    for c in present]
    conf_drop  = [s.loc[c, "confidence_drop"]       for c in present]

    # ---- plot 1: avg detections ----
    fig, ax = plt.subplots(figsize=(9, 5))
    make_bar(ax, xlabels, det_vals,
             "Average Detection Count by Condition", "Avg # Detections")
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "avg_detections_by_condition.png", dpi=150)
    plt.close()
    print("Saved: avg_detections_by_condition.png")

    # ---- plot 2: avg confidence ----
    fig, ax = plt.subplots(figsize=(9, 5))
    make_bar(ax, xlabels, conf_vals,
             "Average Detection Confidence by Condition",
             "Avg Confidence", fmt=".3f", ylim=(0, 1.05))
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "avg_confidence_by_condition.png", dpi=150)
    plt.close()
    print("Saved: avg_confidence_by_condition.png")

    # ---- plot 3: detection drop % ----
    fig, ax = plt.subplots(figsize=(9, 5))
    make_bar(ax, xlabels, det_drop,
             "Detection Count Drop vs. Original (%)", "Drop (%)", fmt=".1f")
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "detection_drop_pct.png", dpi=150)
    plt.close()
    print("Saved: detection_drop_pct.png")

    # ---- plot 4: confidence drop ----
    fig, ax = plt.subplots(figsize=(9, 5))
    make_bar(ax, xlabels, conf_drop,
             "Confidence Drop vs. Original", "Conf Drop", fmt=".3f")
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "confidence_drop.png", dpi=150)
    plt.close()
    print("Saved: confidence_drop.png")

    print(f"\nAll plots saved to results/plots/")
    return summary


if __name__ == "__main__":
    main()
