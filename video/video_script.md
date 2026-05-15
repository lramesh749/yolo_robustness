# Video Script — 5-Minute Presentation
# "Robustness of YOLO Object Detection Under Common Image Corruptions"

---

## Slide 1 — Title (0:00–0:20)

"Hi, my name is [your name], and this is my CMSC 426 final project:
*Robustness of YOLO Object Detection Under Common Image Corruptions.*

The core question I'm investigating is: if you take a state-of-the-art object
detector and feed it a corrupted image — blurry, dark, noisy, or compressed —
how badly does it fail?

Let's find out."

---

## Slide 2 — Motivation (0:20–1:00)

"Object detectors like YOLO are used in autonomous driving, surveillance
cameras, and robotics. In all of these settings, the input image is often
*not* clean. You get motion blur from a shaking camera, darkness at night,
sensor noise in low light, and heavy JPEG compression from video streams.

But most benchmarks — COCO, for example — only report accuracy on clean images.
So we don't always know how much these real-world degradations actually hurt.

This is exactly what Hendrycks and Dietterich studied in 2019 for *image
classification* with their ImageNet-C benchmark. My project does something
similar, but for *object detection*, using a modern YOLO model."

---

## Slide 3 — Method and Pipeline (1:00–1:50)

"Here's how the experiment works.

I start with 15 images from the COCO validation set — a standard benchmark
dataset with common objects like people, cars, buses, and dogs.

Then I apply six corruptions to every image:
- Gaussian blur with a 21-by-21 kernel
- Low brightness — scaling pixels to 30% of their original value
- Gaussian noise with sigma equals 25
- Occlusion — five random black rectangles covering parts of the image
- Heavy JPEG compression at quality 10 out of 100
- And a 30-degree rotation

That gives me 7 conditions total: the original plus the 6 corrupted versions.

I then run YOLOv8n on every single image — that's 105 inference calls — and
record two main metrics: how many objects were detected, and what the average
detection confidence was.

Everything is automated in Python using the Ultralytics YOLO package and
OpenCV."

---

## Slide 4 — Corruption Examples (1:50–2:20)

"Let me show you what the corruptions actually look like.

[Show side-by-side images: original vs. each corruption]

You can see that blur smears the image significantly — the objects are still
visible to a human, but the texture information that YOLO uses to identify
objects is degraded.

Dark removes most of the intensity signal. At 30% brightness, everything
looks like a dim silhouette.

Noise adds random pixel-level interference.

Occlusion physically hides parts of objects with black rectangles.

JPEG at quality 10 produces visible blocking artifacts throughout the image.

And rotation tilts the scene — which matters because YOLO uses axis-aligned
bounding boxes."

---

## Slide 5 — Quantitative Results (2:20–3:30)

"Here are the results. [Show Table 1 and bar charts]

On the original images, YOLO detected an average of [X.X] objects per image
with an average confidence of [X.XXX].

Looking at the detection count drop:
- JPEG compression caused the largest reduction — 46.8% fewer objects detected
  on average. That's nearly half the detections gone.
- Gaussian noise was next at 36.7%, followed by blur at 35.4%.
- Rotation caused a 27.8% drop — significant, even though the objects are
  still fully visible.
- Occlusion, surprisingly, caused only a 10.1% drop at this setting. The
  rectangles don't cover quite enough of each object to consistently drop it
  below the confidence threshold.

The most counterintuitive result: low brightness caused only a 12.7% detection
drop — and the average confidence actually went *up* by 0.039 points. The model
becomes *more* confident under darkness, because it only fires on the few very
salient objects and ignores the rest.

For confidence overall, JPEG caused the largest drop: 0.254 points — going
from 0.68 on the originals down to 0.43.

[Reference the bar charts on the slide]"

---

## Slide 6 — Qualitative Examples (3:30–4:10)

"Now let's look at what the detections actually look like in the annotated outputs.

[Show annotated images from results/visuals/]

On the original, YOLO correctly detects the bus, people, and other objects
with high confidence.

Under blur, [describe specific observation — e.g., 'the person in the
background disappears but the large bus still gets detected'].

Under dark, [describe specific observation].

One interesting finding: under rotation, the bounding boxes are still
axis-aligned even though the object itself is tilted. This is a fundamental
limitation of the YOLO architecture — it doesn't produce rotated boxes."

---

## Slide 7 — Findings, Limitations, and Conclusion (4:10–5:00)

"To summarize the findings:

First: JPEG compression at quality=10 is the single most destructive corruption
— 46.8% fewer detections and the biggest confidence drop.

Second: Blur and noise are nearly as harmful at 35–37% detection drops. They
destroy the high-frequency texture information that YOLO's feature pyramid
depends on.

Third: Low brightness is counterintuitively mild in terms of detection count,
but the model is compensating by only detecting the most obvious objects —
which is actually a silent failure mode in practice.

Now for the limitations. The dataset is small — 15 images — so these are
directional findings, not statistically robust conclusions. I only test one
severity level per corruption. And I'm using proxy metrics, not true mAP,
because I didn't annotate ground-truth boxes.

In conclusion: off-the-shelf YOLOv8n is meaningfully sensitive to common
image corruptions. If you're deploying YOLO in a camera system that produces
blurry or dark frames, you should expect significantly fewer detections, not
just lower confidence scores.

Future work could test at multiple severity levels, compare against other
detectors like Faster R-CNN, or evaluate preprocessing-based mitigations.

Thanks for watching."

---

*[Recording tips: speak at a natural pace, aim for 4:45–5:00 total. You can
paraphrase this script — it doesn't have to be word-for-word. Have your slides
open and reference the plots as you talk.]*
