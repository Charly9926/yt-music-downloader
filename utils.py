import re
from pathlib import Path

INVALID_CHARS = r'[<>:"/\\|?*]'


def sanitize_filename(name: str) -> str:
    """
    Create filesystem-safe filename.
    """
    cleaned = re.sub(INVALID_CHARS, "_", name)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned


def ensure_directory(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
