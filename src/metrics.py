# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

from models import ExecutionSegment, ProcessInput, ProcessResult, SimulationResult
from scheduler_utils import merge_adjacent_segments


def build_process_results(
    processes: list[ProcessInput],
    segments: list[ExecutionSegment],
) -> list[ProcessResult]:
    completion_lookup: dict[str, int] = {}

    for segment in segments:
        if segment.pid == "IDLE":
            continue
        completion_lookup[segment.pid] = segment.end_time

    results: list[ProcessResult] = []
    for process in sorted(processes, key=lambda item: item.input_order):
        completion_time = completion_lookup[process.pid]
        turnaround_time = completion_time - process.arrival_time
        waiting_time = turnaround_time - process.burst_time
        results.append(
            ProcessResult(
                pid=process.pid,
                arrival_time=process.arrival_time,
                burst_time=process.burst_time,
                priority=process.priority,
                completion_time=completion_time,
                turnaround_time=turnaround_time,
                waiting_time=waiting_time,
            )
        )

    return results


def compute_average_metrics(process_results: list[ProcessResult]) -> tuple[float, float]:
    if not process_results:
        return 0.0, 0.0

    count = len(process_results)
    avg_waiting = sum(item.waiting_time for item in process_results) / count
    avg_turnaround = sum(item.turnaround_time for item in process_results) / count
    return avg_waiting, avg_turnaround


def build_simulation_result(
    algorithm_name: str,
    processes: list[ProcessInput],
    segments: list[ExecutionSegment],
    notes: str = "",
) -> SimulationResult:
    normalized_segments = merge_adjacent_segments(segments)
    process_results = build_process_results(processes, normalized_segments)
    average_waiting_time, average_turnaround_time = compute_average_metrics(process_results)

    return SimulationResult(
        algorithm_name=algorithm_name,
        segments=normalized_segments,
        process_results=process_results,
        average_waiting_time=average_waiting_time,
        average_turnaround_time=average_turnaround_time,
        notes=notes,
    )
