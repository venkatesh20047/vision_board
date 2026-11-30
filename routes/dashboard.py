from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for
)

import os

from streaming.video_stream import VideoProcessor

from utils.report_generator import (
    ReportGenerator
)

dashboard_bp = Blueprint(
    "dashboard",
    __name__
)


@dashboard_bp.route("/")
def dashboard():

    return render_template(
        "dashboard.html"
    )


@dashboard_bp.route(
    "/analyze",
    methods=["POST"]
)
def analyze():

    try:

        video = request.files.get(
            "video"
        )

        if not video:

            return redirect(
                url_for(
                    "dashboard.dashboard"
                )
            )

        os.makedirs(
            "uploads",
            exist_ok=True
        )

        os.makedirs(
            "static/processed",
            exist_ok=True
        )

        os.makedirs(
            "static/reports",
            exist_ok=True
        )

        upload_path = os.path.join(
            "uploads",
            video.filename
        )

        video.save(
            upload_path
        )

        output_path = os.path.join(
            "static",
            "processed",
            f"processed_{video.filename}"
        )

        processor = VideoProcessor()

        summary = processor.process_video(
            upload_path,
            output_path
        )

        csv_file = (
            ReportGenerator.generate_csv(
                summary
            )
        )

        pdf_file = (
            ReportGenerator.generate_pdf(
                summary
            )
        )

        return render_template(
            "results.html",
            summary=summary,
            video_file=f"processed/processed_{video.filename}",
            csv_file=f"reports/{csv_file}",
            pdf_file=f"reports/{pdf_file}"
        )

    except Exception as e:

        print(
            f"[ERROR] {e}"
        )

        return str(e)