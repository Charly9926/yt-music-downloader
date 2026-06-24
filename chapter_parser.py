import re
from typing import List

from models import Chapter

LINE_PATTERN = re.compile(
    r"""
    ^\s*
    (?:(?P<index>\d+)\.\s*)?
    (?P<time>\d{1,2}:\d{2}(?::\d{2})?)?
    \s*[-–:]?\s*
    (?P<title>.+)
    $
    """,
    re.VERBOSE,
)


def timestamp_to_seconds(ts: str) -> int:
    parts = list(map(int, ts.split(":")))

    if len(parts) == 2:
        m, s = parts
        return m * 60 + s
    elif len(parts) == 3:
        h, m, s = parts
        return h * 3600 + m * 60 + s

    return 0


def parse_chapters_from_description(description: str) -> List[Chapter]:
    chapters: List[Chapter] = []

    for line in description.splitlines():
        match = LINE_PATTERN.match(line.strip())
        if not match:
            continue

        title = match.group("title").strip()
        time_str = match.group("time")

        # ignorar basura
        if not title:
            continue

        # solo capitulos con timestamp
        if not time_str:
            continue

        chapters.append(
            Chapter(
                title=title,
                start_time=timestamp_to_seconds(time_str),
                end_time=0,
            )
        )

    chapters.sort(key=lambda c: c.start_time)

    # calcular end_time
    for i in range(len(chapters)):
        if i < len(chapters) - 1:
            chapters[i].end_time = chapters[i + 1].start_time
        else:
            chapters[i].end_time = float("inf")

    return chapters
