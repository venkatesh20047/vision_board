import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "yolo11n-seg.pt"
)

CONFIDENCE_THRESHOLD = 0.40

LOW_THRESHOLD = 5
MEDIUM_THRESHOLD = 15