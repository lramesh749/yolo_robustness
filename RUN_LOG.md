# Run log

## prepare_dataset.py

Pulled 17 images into data/original/: bus.jpg and zidane.jpg from the ultralytics
test assets, plus 15 from COCO val2017.

## corrupt_images.py

17 images x 6 conditions = 102 corrupted images written into
data/corrupted/{blur,dark,noise,occlusion,jpeg,rotation_or_resize}/.

## run_yolo.py

Ran yolov8n.pt on the 17 originals + 102 corrupted
= 119 total inferences. Wrote 119 rows to results/csv/detections.csv and saved
annotated images to results/visuals/<condition>/.

Per-condition averages:

```
original:           avg_det=4.65  avg_conf=0.680
blur:               avg_det=3.00  avg_conf=0.599
dark:               avg_det=4.06  avg_conf=0.719
noise:              avg_det=2.65  avg_conf=0.636
occlusion:          avg_det=4.00  avg_conf=0.586
jpeg:               avg_det=2.47  avg_conf=0.426
rotation_or_resize: avg_det=3.35  avg_conf=0.605
```

## analyze_results.py

results/csv/summary_by_condition.csv and 4 bar charts under results/plots/.

| Condition | Avg Det | Avg Conf | Det Drop | Conf Drop |
|---|---|---|---|---|
| original  | 4.65 | 0.680 |  0.0% |  0.000 |
| blur      | 3.00 | 0.599 | 35.4% |  0.081 |
| dark      | 4.06 | 0.719 | 12.7% | -0.039 |
| noise     | 2.65 | 0.636 | 43.0% |  0.044 |
| occlusion | 4.00 | 0.586 | 13.9% |  0.094 |
| jpeg      | 2.47 | 0.426 | 46.8% |  0.254 |
| rotation  | 3.35 | 0.605 | 27.8% |  0.074 |

JPEG at quality=10 caused the biggest detection drop (46.8%) and confidence drop
(0.254). Noise was second worst at 43.0%, then blur at 35.4% and rotation at 27.8%.
Dark was the smallest hit at 12.7%, and average confidence actually went up a bit
under dark (-0.039).

## Outputs

```
data/original/                   17 source images
data/corrupted/<condition>/      102 corrupted images
results/visuals/<condition>/     119 annotated images
results/csv/detections.csv       119 rows
results/csv/summary_by_condition.csv  7 rows
results/plots/                   4 png bar charts
```
