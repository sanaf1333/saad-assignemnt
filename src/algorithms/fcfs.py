# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

from constants import IDLE_PID
from metrics import build_simulation_result
from models import ExecutionSegment, ProcessInput, SimulationResult
from scheduler_utils import clone_processes
from validation import validate_process_rows


def run_fcfs(processes: list[ProcessInput]) -> SimulationResult:
    jobs = clone_processes(validate_process_rows(processes))
    jobs.sort(key=lambda process: (process.arrival_time, process.input_order))

    current_time = 0
    segments: list[ExecutionSegment] = []

    for process in jobs:
        if process.arrival_time > current_time:
            segments.append(ExecutionSegment(IDLE_PID, current_time, process.arrival_time))
            current_time = process.arrival_time

        start_time = current_time
        end_time = start_time + process.burst_time
        segments.append(ExecutionSegment(process.pid, start_time, end_time))
        current_time = end_time

    return build_simulation_result(
        algorithm_name="FCFS",
        processes=jobs,
        segments=segments,
        notes="Processes run in the same order they arrive.",
    )
