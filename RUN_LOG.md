# RUN LOG — YOLO Robustness Pipeline

---

## Environment

- Date: 2026-05-15
- OS: macOS Darwin 25.4.0
- Python: 3.10 (miniforge3)
- Key packages: ultralytics (latest), opencv-python, numpy, pandas, matplotlib

---

## Step 0: Setup

```bash
cd /Users/lramesh/Desktop/yolo_robustness
pip install -r requirements.txt
```

Status: OK
Notes: All packages already available in environment; no errors.

---

## Step 1: Prepare dataset (`prepare_dataset.py`)

Status: OK
Images collected: 17 total
  - 2 from ultralytics built-in assets (bus.jpg, zidane.jpg)
  - 15 COCO val2017 images downloaded successfully from
    http://images.cocodataset.org/val2017/
  - All COCO IDs resolved successfully
Saved to: data/original/
Runtime: ~3.3s

---

## Step 2: Apply corruptions (`corrupt_images.py`)

Status: OK
Images processed: 17 × 6 conditions = 102 corrupted images
Saved to: data/corrupted/{blur,dark,noise,occlusion,jpeg,rotation_or_resize}/
Runtime: ~1.0s

---

## Step 3: Run YOLO inference (`run_yolo.py`)

Status: OK
Model: yolov8n.pt (~6.2 MB, downloaded from ultralytics GitHub release assets)
Total inference calls: 17 images × 7 conditions = 119 calls
CSV saved: results/csv/detections.csv (119 rows)
Runtime: ~7.7s

Per-condition summary from console:
  original:           avg_det=4.65, avg_conf=0.680
  blur:               avg_det=3.00, avg_conf=0.599
  dark:               avg_det=4.06, avg_conf=0.719
  noise:              avg_det=2.94, avg_conf=0.590
  occlusion:          avg_det=4.18, avg_conf=0.567
  jpeg:               avg_det=2.47, avg_conf=0.426
  rotation_or_resize: avg_det=3.35, avg_conf=0.605

---

## Step 4: Analyze results (`analyze_results.py`)

Status: OK (after one bug fix — see Errors section)
Summary CSV: results/csv/summary_by_condition.csv
Plots saved:
  - results/plots/avg_detections_by_condition.png
  - results/plots/avg_confidence_by_condition.png
  - results/plots/detection_drop_pct.png
  - results/plots/confidence_drop.png

---

## Full pipeline run

```bash
python src/run_all.py
```

Status: OK (after bug fix applied)
Total wall-clock time: ~12s (excluding initial package setup)
All 4 steps completed successfully.

---

## Key Results

| Condition | Avg Det | Avg Conf | Det Drop % | Conf Drop |
|---|---|---|---|---|
| original  | 4.65 | 0.680 |  0.0% |  0.000 |
| blur      | 3.00 | 0.599 | 35.4% |  0.081 |
| dark      | 4.06 | 0.719 | 12.7% | −0.039 |
| noise     | 2.94 | 0.590 | 36.7% |  0.090 |
| occlusion | 4.18 | 0.567 | 10.1% |  0.113 |
| jpeg      | 2.47 | 0.426 | 46.8% |  0.254 |
| rotation  | 3.35 | 0.605 | 27.8% |  0.074 |

Worst corruption (detection drop): JPEG (−46.8%)
Worst corruption (confidence drop): JPEG (−0.254)
Most surprising result: Dark increases average confidence (−0.039 = slight gain)

---

## Errors and Fixes

| Error | Fix Applied |
|---|---|
| `ValueError: Array conditional must be same shape as self` in analyze_results.py line 85 — pandas `.where()` called with a scalar bool instead of a Series | Replaced `.where(scalar, 0)` with an `if/else` conditional around the entire expression |

---

## Output Locations

| File | Description |
|---|---|
| data/original/ (17 images) | Source COCO val2017 images |
| data/corrupted/*/  (102 images) | One folder per corruption |
| results/visuals/*/ (119 images) | YOLO-annotated images per condition |
| results/csv/detections.csv | 119 rows: one per image×condition |
| results/csv/summary_by_condition.csv | 7 rows: per-condition averages |
| results/plots/*.png (4 files) | Bar charts for the report |
