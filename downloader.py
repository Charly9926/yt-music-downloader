import logging
import shutil
import subprocess
from pathlib import Path
from typing import Any, Dict, Tuple

import yt_dlp
from yt_dlp.utils import DownloadError

from exceptions import FFmpegNotFoundError, VideoUnavailableError

logger = logging.getLogger(__name__)


class YouTubeDownloader:
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir

    @staticmethod
    def validate_environment() -> None:
        if shutil.which("ffmpeg") is None:
            raise FFmpegNotFoundError("ffmpeg was not found in PATH.")

    @staticmethod
    # Retorna True si el mp3 tiene un video stream (cover art embebido).
    def has_embedded_cover(mp3_file: Path) -> bool:
        result = subprocess.run(
            [
                "ffprobe",
                "-hide_banner",
                "-loglevel",
                "error",
                "-select_streams",
                "v",
                "-show_entries",
                "stream=codec_type",
                "-of",
                "csv=p=0",
                str(mp3_file),
            ],
            capture_output=True,
            text=True,
        )
        return "video" in result.stdout

    def extract_info(self, url: str) -> Dict[str, Any]:
        options: Dict[str, Any] = {
            "quiet": True,
            "skip_download": True,
        }
        with yt_dlp.YoutubeDL(options) as ydl:  # type: ignore
            return ydl.extract_info(url, download=False)  # type: ignore

    def download_audio(self, url: str) -> Tuple[Dict[str, Any], Path]:
        output_template = str(self.output_dir / "%(title)s.%(ext)s")
        options: Dict[str, Any] = {
            "format": "bestaudio/best",
            "outtmpl": output_template,
            "noplaylist": True,
            "writethumbnail": True,
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "320",
                },
                {"key": "EmbedThumbnail"},
                {"key": "FFmpegMetadata"},
            ],
        }
        try:
            with yt_dlp.YoutubeDL(options) as ydl:  # type: ignore
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)
                mp3_file = Path(filename).with_suffix(".mp3")
                return info, mp3_file  # type: ignore
        except DownloadError as exc:
            raise VideoUnavailableError(str(exc)) from exc
