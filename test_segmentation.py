import cv2

from ai_engine.detector import (
    PotholeDetector
)

from ai_engine.frame_processor import (
    FrameProcessor
)

detector = PotholeDetector()

processor = FrameProcessor()

image = cv2.imread(
    "test.jpg"
)

results = detector.predict(
    image
)

processed_frame, analytics = (
    processor.process(
        image,
        results
    )
)

print(analytics)

cv2.imshow(
    "VisionBoard",
    processed_frame
)

cv2.waitKey(0)

cv2.destroyAllWindows()