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


def run_priority(processes: list[ProcessInput]) -> SimulationResult:
    jobs = clone_processes(validate_process_rows(processes, require_priority=True))
    total_jobs = len(jobs)
    completed_pids: set[str] = set()
    current_time = min(process.arrival_time for process in jobs)
    segments: list[ExecutionSegment] = []

    if current_time > 0:
        segments.append(ExecutionSegment(IDLE_PID, 0, current_time))

    while len(completed_pids) < total_jobs:
        ready = [
            process
            for process in jobs
            if process.pid not in completed_pids and process.arrival_time <= current_time
        ]

        if not ready:
            next_arrival = min(
                process.arrival_time
                for process in jobs
                if process.pid not in completed_pids
            )
            segments.append(ExecutionSegment(IDLE_PID, current_time, next_arrival))
            current_time = next_arrival
            continue

        selected = min(
            ready,
            key=lambda process: (
                process.priority if process.priority is not None else 0,
                process.arrival_time,
                process.input_order,
            ),
        )
        start_time = current_time
        end_time = current_time + selected.burst_time
        segments.append(ExecutionSegment(selected.pid, start_time, end_time))
        current_time = end_time
        completed_pids.add(selected.pid)

    return build_simulation_result(
        algorithm_name="Priority",
        processes=jobs,
        segments=segments,
        notes="Lower numeric values are treated as higher priority.",
    )
