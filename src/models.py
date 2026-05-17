# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class ProcessInput:
    pid: str
    arrival_time: int
    burst_time: int
    priority: int | None = None
    input_order: int = 0


@dataclass(slots=True)
class ExecutionSegment:
    pid: str
    start_time: int
    end_time: int


@dataclass(slots=True)
class ProcessResult:
    pid: str
    arrival_time: int
    burst_time: int
    priority: int | None
    completion_time: int
    turnaround_time: int
    waiting_time: int


@dataclass(slots=True)
class SimulationResult:
    algorithm_name: str
    segments: list[ExecutionSegment] = field(default_factory=list)
    process_results: list[ProcessResult] = field(default_factory=list)
    average_waiting_time: float = 0.0
    average_turnaround_time: float = 0.0
    notes: str = ""
