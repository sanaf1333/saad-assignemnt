# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

from models import ProcessInput


SAMPLE_DATASETS: dict[str, list[ProcessInput]] = {
    "Balanced Demo": [
        ProcessInput("P1", 0, 6, 2, 0),
        ProcessInput("P2", 2, 2, 1, 1),
        ProcessInput("P3", 4, 8, 3, 2),
        ProcessInput("P4", 5, 3, 2, 3),
    ],
    "Preemption Demo": [
        ProcessInput("P1", 0, 8, 3, 0),
        ProcessInput("P2", 1, 4, 2, 1),
        ProcessInput("P3", 2, 2, 1, 2),
        ProcessInput("P4", 4, 1, 0, 3),
    ],
    "Idle CPU Demo": [
        ProcessInput("P1", 2, 3, 2, 0),
        ProcessInput("P2", 5, 4, 1, 1),
        ProcessInput("P3", 6, 2, 3, 2),
    ],
}
