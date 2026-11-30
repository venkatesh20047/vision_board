import cv2
import numpy as np

from ai_engine.severity import (
    SeverityCalculator
)


class FrameProcessor:

    def process(
        self,
        frame,
        results
    ):

        analytics = []

        if results is None:

            return frame, analytics

        result = results[0]

        if result.masks is None:

            return frame, analytics

        masks = (
            result.masks
            .data
            .cpu()
            .numpy()
        )

        for mask in masks:

            mask = cv2.resize(
                mask,
                (
                    frame.shape[1],
                    frame.shape[0]
                )
            )

            binary_mask = (
                mask > 0.5
            ).astype(np.uint8)

            contours, _ = cv2.findContours(
                binary_mask,
                cv2.RETR_EXTERNAL,
                cv2.CHAIN_APPROX_SIMPLE
            )

            overlay = frame.copy()

            cv2.drawContours(
                overlay,
                contours,
                -1,
                (0, 0, 255),
                thickness=cv2.FILLED
            )

            frame = cv2.addWeighted(
                overlay,
                0.35,
                frame,
                0.65,
                0
            )

            cv2.drawContours(
                frame,
                contours,
                -1,
                (0, 255, 0),
                2
            )

            info = (
                SeverityCalculator
                .calculate(
                    binary_mask,
                    frame.shape
                )
            )

            analytics.append(info)

            if len(contours) > 0:

                x, y, w, h = cv2.boundingRect(
                    contours[0]
                )

                cv2.putText(
                    frame,
                    info["level"],
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

        return frame, analytics