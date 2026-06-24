# YouTube Music Downloader (CLI Tool)

This is a small command-line tool written in Python to download audio from YouTube videos and automatically split them into tracks when timestamps or chapters are available.

I built this project as a learning exercise to practice Python, automation, and working with multimedia tools like `yt-dlp` and `ffmpeg`.

---

## Features

- Download audio from YouTube videos using the best available quality
- Convert audio to MP3 format
- Detect YouTube chapters automatically (if available)
- Parse timestamps from video descriptions when chapters are not present
- Split audio into multiple tracks (album-style output)
- Preserve track order and names
- Embed cover art when available
- Works from the terminal (CLI tool)

---

## Requirements

Make sure you have installed:

- Python 3.12+
- ffmpeg
- yt-dlp

### Install dependencies

```bash
pip install yt-dlp
