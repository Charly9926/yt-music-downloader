import argparse
import logging
from pathlib import Path

from chapter_parser import parse_chapters_from_description
from chapter_processor import ChapterProcessor
from downloader import YouTubeDownloader
from models import Chapter
from utils import ensure_directory, sanitize_filename

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


def build_chapters(chapters_data: list[dict]) -> list[Chapter]:
    chapters = []

    seen = set()

    for ch in chapters_data:
        title = ch["title"].strip()

        if title in seen:
            continue

        seen.add(title)

        chapters.append(
            Chapter(
                title=title,
                start_time=ch["start_time"],
                end_time=ch["end_time"],
            )
        )

    return chapters


def fill_missing_end_times(chapters: list[Chapter], total: float):
    for i in range(len(chapters)):
        if i < len(chapters) - 1:
            chapters[i].end_time = chapters[i + 1].start_time
        else:
            chapters[i].end_time = total


def process_url(url: str) -> None:

    download_root = Path("downloads")
    ensure_directory(download_root)

    downloader = YouTubeDownloader(download_root)
    downloader.validate_environment()

    info, mp3_file = downloader.download_audio(url)

    cover_image = None

    for f in download_root.glob("*"):
        if f.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]:
            cover_image = f
            break

    chapters_data = info.get("chapters")

    if chapters_data:
        chapters = build_chapters(chapters_data)
    else:
        chapters = parse_chapters_from_description(info.get("description", ""))

    if not chapters:
        logger.info("No chapters detected. Single file downloaded.")
        logger.info(mp3_file)
        return

    album_name = sanitize_filename(info["title"])
    album_dir = download_root / album_name
    ensure_directory(album_dir)

    ChapterProcessor.split_album(
        mp3_file,
        album_dir,
        chapters,
        cover_image=cover_image,
    )

    logger.info("Album extracted successfully: %s", album_dir)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url", help="YouTube URL")

    args = parser.parse_args()
    process_url(args.url)


if __name__ == "__main__":
    main()
