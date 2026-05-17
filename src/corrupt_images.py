import io
import os

import cv2
import numpy as np
from PIL import Image

np.random.seed(42)

orig_dir = "data/original"
corr_dir = "data/corrupted"

def apply_blur(img):
    return cv2.GaussianBlur(img, (21, 21), 0)

def apply_dark(img):
    out = img.astype(np.float32) * 0.3
    return np.clip(out, 0, 255).astype(np.uint8)

def apply_noise(img):
    noise = np.random.normal(0, 25, img.shape)
    out = img.astype(np.float32) + noise
    return np.clip(out, 0, 255).astype(np.uint8)

def apply_occlusion(img):
    h, w = img.shape[:2]
    out = img.copy()
    for _ in range(5):
        x1 = np.random.randint(0, int(w * 0.7))
        y1 = np.random.randint(0, int(h * 0.7))
        rw = np.random.randint(int(w * 0.1), int(w * 0.3))
        rh = np.random.randint(int(h * 0.1), int(h * 0.3))
        out[y1:min(y1 + rh, h), x1:min(x1 + rw, w)] = 0
    return out

def apply_jpeg(img):
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    buf = io.BytesIO()
    pil.save(buf, format="JPEG", quality=10)
    buf.seek(0)
    return cv2.cvtColor(np.array(Image.open(buf)), cv2.COLOR_RGB2BGR)


def apply_rotation(img):
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), 30, 1.0)
    return cv2.warpAffine(img, M, (w, h), borderValue=(0, 0, 0))

corruptions = {
    "blur": apply_blur,
    "dark": apply_dark,
    "noise": apply_noise,
    "occlusion": apply_occlusion,
    "jpeg": apply_jpeg,
    "rotation_or_resize": apply_rotation,
}

files = sorted(f for f in os.listdir(orig_dir) if f.lower().endswith((".jpg", ".jpeg", ".png")))
print(f"{len(files)} images")

for name, fn in corruptions.items():
    out_dir = os.path.join(corr_dir, name)
    os.makedirs(out_dir, exist_ok=True)
    for f in files:
        img = cv2.imread(os.path.join(orig_dir, f))
        if img is None:
            continue
        cv2.imwrite(os.path.join(out_dir, f), fn(img))
    print(f"{name} done")
