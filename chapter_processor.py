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
        source_has_cover: bool = False,
    ) -> None:
        for index, chapter in enumerate(chapters, start=1):
            output = album_dir / (
                f"{index:02d} - {sanitize_filename(chapter.title)}.mp3"
            )
            start = chapter.start_time
            end = chapter.end_time

            # inputs
            cmd = [
                "ffmpeg",
                "-hide_banner",
                "-loglevel",
                "error",
                "-y",
                "-ss",
                str(start),
                "-i",
                str(source_file),
            ]

            # Mapeos
            if source_has_cover:
                cmd += [
                    "-map",
                    "0:a:0",
                    "-map",
                    "0:v:0",
                ]
            else:
                cmd += ["-map", "0:a:0"]

            # duración
            if end != float("inf"):
                cmd += ["-t", str(end - start)]

            # codec audio
            cmd += [
                "-c:a",
                "libmp3lame",
                "-q:a",
                "0",
            ]

            # cover art
            if source_has_cover:
                cmd += [
                    "-c:v",
                    "copy",  # copia el cover art sin
                    "-id3v2_version",
                    "3",
                    "-metadata:s:v",
                    "title=Album cover",
                    "-metadata:s:v",
                    "comment=Cover (front)",
                    "-disposition:v",
                    "attached_pic",
                ]

            cmd.append(str(output))
            subprocess.run(cmd, check=True)
