from ultralytics import YOLO
import os


class PotholeDetector:

    def __init__(self):

        model_path = os.path.join(
            "models",
            "pothole_seg.pt"
        )

        if not os.path.exists(model_path):
            raise FileNotFoundError(
                f"Model not found: {model_path}"
            )

        self.model = YOLO(model_path)

        print("[INFO] Pothole Model Loaded")

    def predict(self, frame):

        try:

            results = self.model(
                frame,
                verbose=False
            )

            return results

        except Exception as e:

            print(
                f"[ERROR] Prediction Failed: {e}"
            )

            return None