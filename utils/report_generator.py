import csv
import os
from datetime import datetime

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


class ReportGenerator:

    @staticmethod
    def generate_csv(summary):

        os.makedirs(
            "static/reports",
            exist_ok=True
        )

        report_name = (
            f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )

        report_path = os.path.join(
            "static",
            "reports",
            report_name
        )

        with open(
            report_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow(
                ["Metric", "Value"]
            )

            for key, value in summary.items():

                writer.writerow(
                    [key, value]
                )

        return report_name

    @staticmethod
    def generate_pdf(summary):

        os.makedirs(
            "static/reports",
            exist_ok=True
        )

        pdf_name = (
            f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        )

        pdf_path = os.path.join(
            "static",
            "reports",
            pdf_name
        )

        doc = SimpleDocTemplate(
            pdf_path
        )

        styles = getSampleStyleSheet()

        elements = []

        elements.append(
            Paragraph(
                "VisionBoard Infrastructure Report",
                styles["Title"]
            )
        )

        elements.append(
            Spacer(1, 20)
        )

        for key, value in summary.items():

            elements.append(
                Paragraph(
                    f"<b>{key}</b>: {value}",
                    styles["BodyText"]
                )
            )

            elements.append(
                Spacer(1, 8)
            )

        doc.build(elements)

        return pdf_name