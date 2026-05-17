# YOLO Robustness Under Image Corruptions

Final project for CMSC 426 (Computer Vision).

We take a pretrained YOLOv8n detector and check how its detections change
when input images are corrupted in different ways: blur, low brightness,
noise, occlusion, JPEG compression, and rotation.

## Setup

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

`python src/run_all.py`

Individual steps:

```
python src/prepare_dataset.py   # downloads 17 images into data/original/
python src/corrupt_images.py    # makes corrupted copies under data/corrupted/
python src/run_yolo.py          # runs YOLO on everything, writes CSV + annotated images
python src/analyze_results.py   # summary stats and plots
```

## Files

```
data/
  original/                  source images
  corrupted/<condition>/     corrupted copies, one folder per condition
results/
  visuals/                   annotated YOLO outputs
  csv/                       detection metrics
  plots/                     summary plots
src/                         all the scripts
```

## Corruption settings

- blur: cv2.GaussianBlur, kernel 21x21
- dark: pixel values scaled by 0.3
- noise: Gaussian noise, std=25
- occlusion: 5 random black rectangles, each ~10-30% of image dims
- jpeg: PIL JPEG save at quality=10
- rotation_or_resize: 30 degree rotation

with random seed 42.
