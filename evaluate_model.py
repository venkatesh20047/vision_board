from ultralytics import YOLO

model = YOLO("models/visionboard_pothole-2/weights/last.pt")

metrics = model.val(
    data="dataset/data.yaml",
    split="val",
    imgsz=640
)

p = metrics.box.mp
r = metrics.box.mr
f1 = 2 * p * r / (p + r) if (p + r) else 0

print("\n--- Bounding-box metrics ---")
print(f"Precision: {p:.4f}")
print(f"Recall: {r:.4f}")
print(f"F1-score: {f1:.4f}")
print(f"mAP@50: {metrics.box.map50:.4f}")
print(f"mAP@50-95: {metrics.box.map:.4f}")

print("\n--- Segmentation-mask metrics ---")
print(f"Precision: {metrics.seg.mp:.4f}")
print(f"Recall: {metrics.seg.mr:.4f}")
print(f"mAP@50: {metrics.seg.map50:.4f}")
print(f"mAP@50-95: {metrics.seg.map:.4f}")

inference_ms = metrics.speed["inference"]
print("\n--- Performance ---")
print(f"Inference time: {inference_ms:.2f} ms/image")
print(f"FPS: {1000 / inference_ms:.2f}")