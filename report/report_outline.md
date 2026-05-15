# Report Outline — NeurIPS Style (≤ 6 pages)

---

## Abstract (~150 words)
- What: evaluate YOLOv8n robustness under 6 image corruptions
- How: apply corruptions to a 15-image sample set, run YOLO, measure detection
  count and confidence drops
- Key finding: [fill after running — e.g., "dark and blur cause the largest drops"]
- Takeaway: pretrained YOLO is sensitive to low-level image quality

---

## 1. Introduction (~300 words)
- Object detection is critical in autonomous driving, surveillance, robotics
- Real-world images are rarely clean: cameras malfunction, lighting varies,
  compression artifacts appear
- Research question: *How does a state-of-the-art pretrained YOLO detector
  degrade under common image corruptions?*
- Contributions:
  1. Systematic evaluation of YOLOv8n across 6 corruption types
  2. Quantitative metrics: detection count and confidence score
  3. Visual and numerical analysis of which corruptions are most harmful

---

## 2. Motivation (~200 words)
- Gap: ImageNet-C [Hendrycks & Dietterich 2019] studies classification, not detection
- Deployment reality: cameras produce blurry/noisy/compressed images constantly
- Understanding YOLO's failure modes informs when to trust detector output
- This project provides a lightweight, reproducible evaluation framework

---

## 3. Related Work (~300 words)
- YOLO family: Redmon et al. 2016 → YOLOv4 (2020) → YOLOv8 (2023)
- Corruption benchmarks: ImageNet-C, Michaelis et al. 2019 (object detection robustness)
- COCO dataset: Lin et al. 2014

---

## 4. Method (~400 words)
### 4.1 Model
- YOLOv8n: smallest Ultralytics model, ~3M parameters, COCO-pretrained
- Used as-is, no fine-tuning

### 4.2 Dataset
- 15 images from COCO val2017
- Common COCO classes: person, car, bus, dog, bicycle, chair, etc.

### 4.3 Corruptions
Table of 6 corruptions with parameters (see README)

### 4.4 Metrics
- **num_detections**: raw count of boxes with conf ≥ 0.25 (YOLO default)
- **avg_confidence**: mean confidence across all detected boxes
- **detection_drop_pct**: % reduction vs. original
- **confidence_drop**: absolute drop vs. original

---

## 5. Experiments (~200 words)
- Hardware: [fill: CPU/GPU, machine spec]
- Runtime: [fill: total seconds]
- No training; inference only
- Fixed RNG seed (42) for reproducible occlusion patterns

---

## 6. Results (~400 words + figures)
### 6.1 Quantitative
Table: summary_by_condition.csv values
[INSERT TABLE FROM results/csv/summary_by_condition.csv]

### 6.2 Figures
- Figure 1: avg_detections_by_condition.png
- Figure 2: avg_confidence_by_condition.png
- Figure 3: detection_drop_pct.png
- Figure 4: confidence_drop.png

### 6.3 Qualitative
- Include 2–3 side-by-side annotated images from results/visuals/

---

## 7. Discussion (~300 words)
- Which corruption is worst? Why does it make intuitive sense?
- JPEG surprisingly [severe / mild]?
- Rotation shows [fill] — suggests model is not rotation-invariant
- Occlusion directly hides objects, so drop is expected
- Bright/dark: YOLO's normalization may partially compensate

---

## 8. Limitations (~150 words)
- Small dataset (15 images) — results may not generalize
- No ground-truth bounding boxes for true mAP computation
- Single corruption severity per type (one could vary sigma, quality, etc.)
- No comparison to other detectors (Faster R-CNN, DETR, etc.)

---

## 9. Conclusion (~150 words)
- Summary of findings
- Practical implication: which corruptions most impact YOLO deployment
- Future work: multi-severity evaluation, other detectors, robustness fine-tuning

---

## References
(see related_work_notes.md)
