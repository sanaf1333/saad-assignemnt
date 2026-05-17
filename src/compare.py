# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

from models import ProcessInput, SimulationResult
from registry import ALGORITHM_REGISTRY


def run_all_algorithms(processes: list[ProcessInput], quantum: int) -> list[SimulationResult]:
    results: list[SimulationResult] = []

    for algorithm_name in ("FCFS", "SJF", "SRTF", "Priority", "Round Robin"):
        metadata = ALGORITHM_REGISTRY[algorithm_name]
        runner = metadata["runner"]
        if metadata["requires_quantum"]:
            result = runner(processes, quantum)
        else:
            result = runner(processes)
        results.append(result)

    return results
