# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

from errors import ValidationError
from models import ProcessInput


def parse_int(value: str, field_name: str) -> int:
    raw = value.strip()
    if not raw:
        raise ValidationError(f"{field_name} is required.")

    try:
        return int(raw)
    except ValueError as exc:
        raise ValidationError(f"{field_name} must be an integer.") from exc


def validate_time_quantum(value: str) -> int:
    quantum = parse_int(value, "Time quantum")
    if quantum <= 0:
        raise ValidationError("Time quantum must be greater than zero.")
    return quantum


def validate_process_rows(processes: list[ProcessInput], require_priority: bool = False) -> list[ProcessInput]:
    if not processes:
        raise ValidationError("Add at least one process before running the simulation.")

    for process in processes:
        if not process.pid.strip():
            raise ValidationError("Process ID cannot be empty.")
        if process.arrival_time < 0:
            raise ValidationError(f"Arrival time for {process.pid} cannot be negative.")
        if process.burst_time <= 0:
            raise ValidationError(f"Burst time for {process.pid} must be greater than zero.")
        if require_priority and process.priority is None:
            raise ValidationError(f"Priority is required for {process.pid}.")
        if process.priority is not None and process.priority < 0:
            raise ValidationError(f"Priority for {process.pid} cannot be negative.")

    return processes
