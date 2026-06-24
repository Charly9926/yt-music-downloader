class DownloaderError(Exception):
    """Base downloader exception."""


class FFmpegNotFoundError(DownloaderError):
    """FFmpeg not found."""


class VideoUnavailableError(DownloaderError):
    """Video unavailable."""
