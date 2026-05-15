# Related Work Notes

All entries below are real. Items marked **TODO VERIFY** need a
final check before submission (author list, year, or venue detail
I am not 100% certain of).

---

## 1. YOLO — Original Paper

**Redmon, J., Divvala, S., Girshick, R., & Farhadi, A. (2016).**
You Only Look Once: Unified, Real-Time Object Detection.
*Proceedings of the IEEE Conference on Computer Vision and Pattern
Recognition (CVPR), 2016*, pp. 779–788.

- First end-to-end single-shot object detector
- Frames detection as a regression problem on a grid
- Established the speed/accuracy tradeoff that YOLO variants still target
- Why relevant: foundational model in the lineage that leads to YOLOv8

---

## 2. YOLOv4

**Bochkovskiy, A., Wang, C.-Y., & Liao, H.-Y. M. (2020).**
YOLOv4: Optimal Speed and Accuracy of Object Detection.
*arXiv:2004.10934.*

- Major practical improvements: CSP backbone, PANet neck, mosaic augmentation
- Why relevant: represents the generation of YOLO improvements before YOLOv8

---

## 3. YOLOv8 (Ultralytics)

**Jocher, G., Chaurasia, A., & Qiu, J. (2023).**
Ultralytics YOLO (Version 8.0.0) [Computer software].
https://github.com/ultralytics/ultralytics
DOI: 10.5281/zenodo.7347926 — **TODO VERIFY exact DOI**

- Anchor-free architecture, improved neck, built-in training pipeline
- The exact model used in this project (yolov8n.pt)
- Why relevant: this *is* the model being evaluated

---

## 4. ImageNet-C — Corruption Benchmark

**Hendrycks, D., & Dietterich, T. (2019).**
Benchmarking Neural Network Robustness to Common Corruptions and Perturbations.
*International Conference on Learning Representations (ICLR), 2019.*
arXiv:1903.12261

- Defines 15 corruption types at 5 severity levels applied to ImageNet
- Introduces mPC (mean Performance under Corruption) as a standard metric
- Why relevant: the corruption evaluation methodology in this project is
  directly inspired by ImageNet-C; our work extends the concept from
  image classification to object detection on a smaller scale

---

## 5. Object Detection Robustness Benchmark

**Michaelis, C., Mitzkus, B., Geirhos, R., Rusak, E., Bringmann, O.,
Ecker, A. S., Bethge, M., & Brendel, W. (2019).**
Benchmarking Robustness in Object Detection: Autonomous Driving when
Winter is Coming.
*arXiv:1907.07484.* — **TODO VERIFY author order and full list**

- Applies ImageNet-C-style corruptions to object detection benchmarks
- Evaluates Faster R-CNN and other detectors on corrupted COCO images
- Finds detection robustness lags behind classification robustness
- Why relevant: closest prior work to this project; our work repeats the
  spirit of this evaluation using YOLOv8 and a smaller image set

---

## 6. COCO Dataset

**Lin, T.-Y., Maire, M., Belongie, S., Hays, J., Perona, P., Ramanan, D.,
Dollár, P., & Zitnick, C. L. (2014).**
Microsoft COCO: Common Objects in Context.
*European Conference on Computer Vision (ECCV), 2014.*
arXiv:1405.0312

- 80-class detection dataset with ~330K images
- YOLOv8n is pretrained on COCO train2017
- Source of the test images used in this project (COCO val2017)
- Why relevant: provides both the training distribution and test images

---

## How to cite in the report

Use standard NeurIPS citation format, numbered [1]–[6].
Put the full reference list at the end of the paper.
Double-check all TODO VERIFY items against Google Scholar or arXiv
before submission.
