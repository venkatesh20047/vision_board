from ultralytics import YOLO

model = YOLO("yolo11n-seg.pt")

model.train(
    data="dataset/data.yaml",
    epochs=30,
    imgsz=640,
    batch=2,
    device="cpu",
    workers=2,
    project="training_runs",
    name="visionboard_pothole"
)