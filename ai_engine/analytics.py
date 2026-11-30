import numpy as np


class AnalyticsEngine:

    @staticmethod
    def generate(analytics_list):

        if len(analytics_list) == 0:

            return {
                "total_potholes": 0,
                "critical": 0,
                "medium": 0,
                "low": 0,
                "average_severity": 0,
                "road_health": 100,
                "road_status": "GOOD"
            }

        critical = 0
        medium = 0
        low = 0

        severity_values = []

        for item in analytics_list:

            severity_values.append(
                item["severity"]
            )

            if item["level"] == "CRITICAL":

                critical += 1

            elif item["level"] == "MEDIUM":

                medium += 1

            else:

                low += 1

        avg_severity = float(
            round(
                np.mean(
                    severity_values
                ),
                2
            )
        )

        road_health = max(
            0,
            round(
                100 - avg_severity,
                2
            )
        )

        if road_health >= 80:

            road_status = "GOOD"

        elif road_health >= 50:

            road_status = "WARNING"

        else:

            road_status = "DANGEROUS"

        return {

            "total_potholes": len(
                analytics_list
            ),

            "critical": critical,

            "medium": medium,

            "low": low,

            "average_severity":
            avg_severity,

            "road_health":
            road_health,

            "road_status":
            road_status
        }