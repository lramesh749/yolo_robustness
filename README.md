# YOLO Robustness Under Image Corruptions

**CMSC 426 Computer Vision — Final Project**

## Project Description

This project evaluates how a pretrained YOLOv8n object detector behaves when
input images are corrupted by six common degradations: Gaussian blur, low
brightness, Gaussian noise, random occlusion, JPEG compression, and 30° rotation.
All results are produced by actually running the code — no numbers are fabricated.

## Setup

```bash
# 1. Clone / enter the project directory
cd yolo_robustness

# 2. (Recommended) create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

Requirements: Python 3.9+, ~500 MB disk for model + images.

## Running the Full Pipeline

```bash
# From the project root:
python src/run_all.py
```

This single command:
1. Downloads ~15 sample images into `data/original/` (skips if already present)
2. Generates 6 corrupted variants per image
3. Runs YOLOv8n on every image and saves detections
4. Produces summary CSVs and bar-chart figures

Estimated runtime: **5–15 minutes** (mostly COCO image download + YOLO inference).

## Running Steps Individually

```bash
python src/prepare_dataset.py   # download images
python src/corrupt_images.py    # create corrupted copies
python src/run_yolo.py          # YOLO inference → CSV
python src/analyze_results.py   # summary stats + plots
```

## Expected Outputs

| Path | Contents |
|---|---|
| `data/original/` | 10–20 source images |
| `data/corrupted/<condition>/` | corrupted copies per condition |
| `results/visuals/<condition>/` | annotated YOLO detection images |
| `results/csv/detections.csv` | per-image metrics (all conditions) |
| `results/csv/summary_by_condition.csv` | averaged stats per condition |
| `results/plots/*.png` | 4 bar-chart figures |

## Folder Structure

```
yolo_robustness/
├── data/
│   ├── original/                  source images
│   └── corrupted/
│       ├── blur/
│       ├── dark/
│       ├── noise/
│       ├── occlusion/
│       ├── jpeg/
│       └── rotation_or_resize/
├── results/
│   ├── visuals/                   annotated images per condition
│   ├── csv/                       detections.csv, summary_by_condition.csv
│   └── plots/                     PNG bar charts
├── src/
│   ├── prepare_dataset.py
│   ├── corrupt_images.py
│   ├── run_yolo.py
│   ├── analyze_results.py
│   └── run_all.py
├── report/
│   ├── report_outline.md
│   ├── related_work_notes.md
│   └── report_draft.md
├── video/
│   ├── video_script.md
│   └── slide_outline.md
├── requirements.txt
├── README.md
└── RUN_LOG.md
```

## Corruption Parameters

| Condition | Implementation | Setting |
|---|---|---|
| Blur | Gaussian blur | kernel 21×21 |
| Dark | Pixel scaling | ×0.3 (70% darker) |
| Noise | Gaussian noise | σ=25 |
| Occlusion | 5 black rectangles | 10–30% of image per rect |
| JPEG | PIL save quality | quality=10 |
| Rotation | cv2.warpAffine | 30° clockwise |

## Troubleshooting

**COCO images fail to download**
COCO's CDN may be slow. The script will still use any images it got from
ultralytics assets. You can also manually drop JPEG/PNG files into `data/original/`
before running.

**`yolov8n.pt` download fails**
Ultralytics caches models in `~/.cache/ultralytics/`. If you are offline, copy
a pre-downloaded `yolov8n.pt` into that folder or into the project root.

**`cv2` import error**
Run `pip install opencv-python`. If on a headless server, use `opencv-python-headless`.

**Too few images**
Manually add any JPEG/PNG images containing people, cars, animals, etc. to
`data/original/` and re-run the pipeline.
