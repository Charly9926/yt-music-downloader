import subprocess
from pathlib import Path
from typing import List

from models import Chapter
from utils import sanitize_filename


class ChapterProcessor:
    @staticmethod
    def split_album(
        source_file: Path,
        album_dir: Path,
        chapters: List[Chapter],
        cover_image: Path | None = None,
    ) -> None:

        for index, chapter in enumerate(chapters, start=1):
            output = album_dir / (
                f"{index:02d} - {sanitize_filename(chapter.title)}.mp3"
            )

            start = chapter.start_time
            end = chapter.end_time

            # duración
            if end == float("inf"):
                duration_args = []
            else:
                duration_args = ["-t", str(end - start)]

            cmd = [
                "ffmpeg",
                "-hide_banner",
                "-loglevel",
                "error",
                "-y",
                "-i",
                str(source_file),
                "-ss",
                str(start),
                *duration_args,
            ]

            # AUDIO ENCODE
            cmd += [
                "-c:a",
                "libmp3lame",
                "-q:a",
                "0",
            ]

            # =========================
            # COVER ART (OPCIÓN 1 FIX)
            # =========================
            if cover_image and cover_image.exists():
                cmd += [
                    "-i",
                    str(cover_image),
                    "-map",
                    "0:a:0",
                    "-map",
                    "1:v:0",
                    "-c:v",
                    "mjpeg",
                    "-id3v2_version",
                    "3",
                    "-metadata:s:v",
                    "title=Album cover",
                    "-metadata:s:v",
                    "comment=Cover (front)",
                    "-disposition:v",
                    "attached_pic",
                ]
            else:
                cmd += [
                    "-map",
                    "0:a:0",
                ]

            cmd.append(str(output))

            subprocess.run(cmd, check=True)
