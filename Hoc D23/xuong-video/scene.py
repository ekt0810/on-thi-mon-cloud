from dataclasses import dataclass


@dataclass(frozen=True)
class Scene:
    title: str
    page: str
    kind: str
    speech: tuple
    labels: tuple = ()
    answer: int = -1
    question: str = ""
    pause_seconds: int = 5
