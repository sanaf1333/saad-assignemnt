# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

from models import ExecutionSegment, ProcessInput


def clone_processes(processes: list[ProcessInput]) -> list[ProcessInput]:
    return [
        ProcessInput(
            pid=process.pid,
            arrival_time=process.arrival_time,
            burst_time=process.burst_time,
            priority=process.priority,
            input_order=process.input_order,
        )
        for process in processes
    ]


def append_segment(segments: list[ExecutionSegment], pid: str, start_time: int, end_time: int) -> None:
    if start_time == end_time:
        return

    if segments and segments[-1].pid == pid and segments[-1].end_time == start_time:
        segments[-1].end_time = end_time
        return

    segments.append(ExecutionSegment(pid=pid, start_time=start_time, end_time=end_time))


def merge_adjacent_segments(segments: list[ExecutionSegment]) -> list[ExecutionSegment]:
    merged: list[ExecutionSegment] = []
    for segment in segments:
        append_segment(merged, segment.pid, segment.start_time, segment.end_time)
    return merged


def get_next_arrival_time(processes: list[ProcessInput], current_time: int, completed_pids: set[str]) -> int | None:
    future_arrivals = [
        process.arrival_time
        for process in processes
        if process.pid not in completed_pids and process.arrival_time > current_time
    ]
    return min(future_arrivals) if future_arrivals else None


def sort_by_input_order(processes: list[ProcessInput]) -> list[ProcessInput]:
    return sorted(processes, key=lambda process: process.input_order)
