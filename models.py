from dataclasses import dataclass


@dataclass(slots=True)
class Chapter:
    title: str
    start_time: float
    end_time: float
