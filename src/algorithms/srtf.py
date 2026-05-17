# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

from constants import IDLE_PID
from metrics import build_simulation_result
from models import ExecutionSegment, ProcessInput, SimulationResult
from scheduler_utils import clone_processes, append_segment
from validation import validate_process_rows


def run_srtf(processes: list[ProcessInput]) -> SimulationResult:
    jobs = clone_processes(validate_process_rows(processes))
    remaining_time = {process.pid: process.burst_time for process in jobs}
    completed_pids: set[str] = set()
    current_time = 0
    segments: list[ExecutionSegment] = []

    while len(completed_pids) < len(jobs):
        ready = [
            process
            for process in jobs
            if process.arrival_time <= current_time and process.pid not in completed_pids
        ]

        if not ready:
            future_arrivals = [
                process.arrival_time
                for process in jobs
                if process.pid not in completed_pids and process.arrival_time > current_time
            ]
            next_arrival = min(future_arrivals)
            append_segment(segments, IDLE_PID, current_time, next_arrival)
            current_time = next_arrival
            continue

        selected = min(
            ready,
            key=lambda process: (
                remaining_time[process.pid],
                process.arrival_time,
                process.input_order,
            ),
        )

        append_segment(segments, selected.pid, current_time, current_time + 1)
        remaining_time[selected.pid] -= 1
        current_time += 1

        if remaining_time[selected.pid] == 0:
            completed_pids.add(selected.pid)

    return build_simulation_result(
        algorithm_name="SRTF",
        processes=jobs,
        segments=segments,
        notes="The CPU always switches to the ready process with the shortest remaining time.",
    )
