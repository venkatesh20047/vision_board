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

if image is None:

    print(
        "[ERROR] test.jpg not found"
    )

    exit()

results = detector.predict(
    image
)

frame, analytics = (
    processor.process(
        image,
        results
    )
)

print("\nAnalytics:\n")

for item in analytics:

    print(item)

cv2.imshow(
    "VisionBoard",
    frame
)

cv2.waitKey(0)

cv2.destroyAllWindows()