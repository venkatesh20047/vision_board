import os
import subprocess
import cv2
import imageio_ffmpeg

from ai_engine.detector import PotholeDetector
from ai_engine.frame_processor import FrameProcessor
from ai_engine.analytics import AnalyticsEngine


class VideoProcessor:

    def __init__(self):
        self.detector = PotholeDetector()
        self.processor = FrameProcessor()

    def process_video(self, input_path, output_path):
        print("[INFO] Starting Video Processing")

        cap = cv2.VideoCapture(input_path)
        if not cap.isOpened():
            raise Exception(f"Cannot Open Video: {input_path}")

        width = 640
        height = 640

        fps = cap.get(cv2.CAP_PROP_FPS)
        if not fps or fps <= 0:
            fps = 25

        # Since only every 5th frame is written, divide FPS by 5 for normal-speed playback
        output_fps = max(1.0, fps / 5)

        # Write raw OpenCV frames to a temporary file first
        temp_output_path = output_path + ".temp.avi"

        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        writer = cv2.VideoWriter(
            temp_output_path,
            fourcc,
            output_fps,
            (width, height)
        )

        all_analytics = []
        frame_count = 0

        try:
            while True:
                success, frame = cap.read()
                if not success:
                    break

                frame_count += 1

                # Process only every 5th frame
                if frame_count % 5 != 0:
                    continue

                frame = cv2.resize(frame, (width, height))
                results = self.detector.predict(frame)
                processed_frame, analytics = self.processor.process(
                    frame,
                    results
                )

                all_analytics.extend(analytics)
                writer.write(processed_frame)

                if frame_count % 100 == 0:
                    print(f"[INFO] Processed Frame {frame_count}")
        finally:
            cap.release()
            writer.release()

        # Re-encode to browser-compatible H.264 MP4
        print("[INFO] Converting Video for Browser Playback")
        ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()

        try:
            subprocess.run(
                [
                    ffmpeg_exe, "-y",
                    "-i", temp_output_path,
                    "-vcodec", "libx264",
                    "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart",
                    output_path
                ],
                check=True
            )
        finally:
            if os.path.exists(temp_output_path):
                os.remove(temp_output_path)

        print("[INFO] Video Processing Finished")

        summary = AnalyticsEngine.generate(all_analytics)
        print(summary)

        return summary