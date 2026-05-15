# Slide Outline — 5-Minute Video Presentation

---

## Slide 1: Title + Research Question

**Title**: Robustness of YOLO Object Detection Under Common Image Corruptions
**Subtitle**: CMSC 426 Computer Vision — Final Project
**Name + Date**

**Bottom of slide**:
> *Research Question: How much does a pretrained YOLOv8n detector degrade
> under six common image corruptions — and which corruptions are worst?*

---

## Slide 2: Motivation

**Header**: Why Does This Matter?

**Three bullet points** (keep concise):
- Real cameras produce blurry, noisy, dark, compressed images
- Standard benchmarks (COCO, ImageNet) only test on *clean* images
- We need to know *which* degradations hurt YOLO most to deploy it safely

**Visual**: Side-by-side of a clean street scene vs. a blurry / dark version
(use an actual image from `data/original/` and `data/corrupted/blur/`)

**Reference**: Hendrycks & Dietterich (2019) — ImageNet-C

---

## Slide 3: Method / Pipeline

**Header**: Experimental Setup

**Pipeline diagram** (can be a simple text flow):
```
COCO val2017 images (15)
        ↓
[Apply 6 corruptions]
Blur | Dark | Noise | Occlusion | JPEG | Rotation
        ↓
YOLOv8n inference (105 total calls)
        ↓
Metrics: detection count, avg confidence
        ↓
Summary table + bar charts
```

**Right side — corruption parameters table**:
| Condition | Setting |
|---|---|
| Blur | Gaussian 21×21 |
| Dark | ×0.30 |
| Noise | σ=25 |
| Occlusion | 5 black rects |
| JPEG | quality=10 |
| Rotation | 30° |

---

## Slide 4: Corruption Examples

**Header**: What the Corruptions Look Like

**Layout**: 2×3 grid of example images (or 3+3)
- Top row: Blur | Dark | Noise
- Bottom row: Occlusion | JPEG | Rotation

**Source**: Pick one visually clear example image and show all 6 variants.
Use images from `data/corrupted/*/`.

**Caption**: "Each corruption is applied deterministically at a fixed severity."

---

## Slide 5: Quantitative Results

**Header**: Detection Metrics by Condition

**Two side-by-side charts**:
- Left: `avg_detections_by_condition.png`
- Right: `detection_drop_pct.png`

**Key result callout box**:
> **JPEG** caused a **46.8%** drop in detections
> and a **0.254** point drop in average confidence.
>
> Dark was the mildest (−12.7%) — and actually *raised* avg confidence.

**Small note**: "17 COCO val2017 images | YOLOv8n | conf threshold = 0.25"

---

## Slide 6: Qualitative Examples

**Header**: Visual Inspection of Detections

**Layout**: 3 side-by-side annotated images for 2–3 corruptions
- e.g., Original | Blur | Dark for the same image

**Source**: Pull from `results/visuals/` — pick one image that shows clear
degradation (e.g., the bus image works well).

**Callout observations** (fill after running):
- "Under blur: [specific observation]"
- "Under dark: [specific observation]"
- "Rotation: bounding boxes remain axis-aligned despite tilted scene"

---

## Slide 7: Findings + Limitations + Conclusion

**Header**: Summary

**Findings (3 bullets)**:
1. JPEG is most harmful: −46.8% detection count, −0.254 avg confidence
2. Darkness is counterintuitively mild (−12.7%) — model only detects most salient objects, raising avg confidence
3. Blur and noise both cause ~35–37% drops — high-frequency texture destruction hurts YOLO the most

**Limitations (2 bullets)**:
- Small dataset (15 images) — directional, not statistically robust
- Single severity per corruption; no ground-truth boxes for mAP

**Conclusion (1 sentence)**:
> Off-the-shelf YOLO is meaningfully sensitive to [fill top corruptions];
> robustness testing should be part of any real-world deployment checklist.

**Future Work (1 bullet)**:
- Multi-severity evaluation, compare detectors, test preprocessing mitigations

---

*[Slide design tips: use a dark or white background consistently, keep text
minimal, let the images and charts do the work. One figure per slide is enough.]*
