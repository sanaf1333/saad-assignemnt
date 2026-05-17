# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

from collections import deque

from constants import IDLE_PID
from metrics import build_simulation_result
from models import ExecutionSegment, ProcessInput, SimulationResult
from scheduler_utils import append_segment, clone_processes
from validation import validate_process_rows


def run_round_robin(processes: list[ProcessInput], quantum: int) -> SimulationResult:
    if quantum <= 0:
        raise ValueError("Round Robin requires a time quantum greater than zero.")

    jobs = clone_processes(validate_process_rows(processes))
    jobs.sort(key=lambda process: (process.arrival_time, process.input_order))

    remaining_time = {process.pid: process.burst_time for process in jobs}
    ready_queue: deque[ProcessInput] = deque()
    queued_pids: set[str] = set()
    completed_pids: set[str] = set()
    segments: list[ExecutionSegment] = []
    current_time = 0
    next_job_index = 0

    while len(completed_pids) < len(jobs):
        while next_job_index < len(jobs) and jobs[next_job_index].arrival_time <= current_time:
            job = jobs[next_job_index]
            if job.pid not in queued_pids and job.pid not in completed_pids:
                ready_queue.append(job)
                queued_pids.add(job.pid)
            next_job_index += 1

        if not ready_queue:
            if next_job_index >= len(jobs):
                break
            next_arrival = jobs[next_job_index].arrival_time
            append_segment(segments, IDLE_PID, current_time, next_arrival)
            current_time = next_arrival
            continue

        current_process = ready_queue.popleft()
        queued_pids.discard(current_process.pid)
        run_for = min(quantum, remaining_time[current_process.pid])
        start_time = current_time
        end_time = current_time + run_for
        append_segment(segments, current_process.pid, start_time, end_time)

        current_time = end_time
        remaining_time[current_process.pid] -= run_for

        while next_job_index < len(jobs) and jobs[next_job_index].arrival_time <= current_time:
            job = jobs[next_job_index]
            if job.pid not in queued_pids and job.pid not in completed_pids:
                ready_queue.append(job)
                queued_pids.add(job.pid)
            next_job_index += 1

        if remaining_time[current_process.pid] > 0:
            ready_queue.append(current_process)
            queued_pids.add(current_process.pid)
        else:
            completed_pids.add(current_process.pid)

    return build_simulation_result(
        algorithm_name="Round Robin",
        processes=jobs,
        segments=segments,
        notes=f"Each process receives up to {quantum} time unit(s) before the CPU rotates to the next ready process.",
    )
