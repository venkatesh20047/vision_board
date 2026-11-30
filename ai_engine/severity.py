import numpy as np


class SeverityCalculator:

    @staticmethod
    def calculate(mask, frame_shape):

        frame_area = (
            frame_shape[0]
            * frame_shape[1]
        )

        pothole_area = np.count_nonzero(
            mask
        )

        severity_percent = (
            pothole_area
            / frame_area
        ) * 100

        if severity_percent < 2:

            level = "LOW"

        elif severity_percent < 5:

            level = "MEDIUM"

        else:

            level = "CRITICAL"

        return {
            "area_pixels": int(
                pothole_area
            ),
            "severity": round(
                severity_percent,
                2
            ),
            "level": level
        }