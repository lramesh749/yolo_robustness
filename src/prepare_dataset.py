import os
import urllib.request

out_dir = "data/original"
os.makedirs(out_dir, exist_ok=True)

urls = [
    ("https://github.com/ultralytics/assets/releases/download/v0.0.0/bus.jpg", "bus.jpg"),
    ("https://github.com/ultralytics/assets/releases/download/v0.0.0/zidane.jpg", "zidane.jpg"),
    ("http://images.cocodataset.org/val2017/000000000139.jpg", "coco_000000000139.jpg"),
    ("http://images.cocodataset.org/val2017/000000000285.jpg", "coco_000000000285.jpg"),
    ("http://images.cocodataset.org/val2017/000000000632.jpg", "coco_000000000632.jpg"),
    ("http://images.cocodataset.org/val2017/000000000724.jpg", "coco_000000000724.jpg"),
    ("http://images.cocodataset.org/val2017/000000000776.jpg", "coco_000000000776.jpg"),
    ("http://images.cocodataset.org/val2017/000000001268.jpg", "coco_000000001268.jpg"),
    ("http://images.cocodataset.org/val2017/000000001532.jpg", "coco_000000001532.jpg"),
    ("http://images.cocodataset.org/val2017/000000001584.jpg", "coco_000000001584.jpg"),
    ("http://images.cocodataset.org/val2017/000000001675.jpg", "coco_000000001675.jpg"),
    ("http://images.cocodataset.org/val2017/000000001761.jpg", "coco_000000001761.jpg"),
    ("http://images.cocodataset.org/val2017/000000002006.jpg", "coco_000000002006.jpg"),
    ("http://images.cocodataset.org/val2017/000000002149.jpg", "coco_000000002149.jpg"),
    ("http://images.cocodataset.org/val2017/000000002261.jpg", "coco_000000002261.jpg"),
    ("http://images.cocodataset.org/val2017/000000002473.jpg", "coco_000000002473.jpg"),
    ("http://images.cocodataset.org/val2017/000000002592.jpg", "coco_000000002592.jpg"),
]

for url, name in urls:
    path = os.path.join(out_dir, name)
    if os.path.exists(path):
        continue
    try:
        urllib.request.urlretrieve(url, path)
        print("got", name)
    except Exception as e:
        print("failed", name, e)

n = len([f for f in os.listdir(out_dir) if f.lower().endswith((".jpg", ".jpeg", ".png"))])
print(f"{n} images in {out_dir}")
