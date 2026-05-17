from algorithms.fcfs import run_fcfs
from models import ProcessInput


def test_fcfs_metrics_and_order() -> None:
    processes = [
        ProcessInput("P1", 0, 5, 2, 0),
        ProcessInput("P2", 1, 3, 1, 1),
        ProcessInput("P3", 2, 1, 3, 2),
    ]

    result = run_fcfs(processes)

    assert [segment.pid for segment in result.segments] == ["P1", "P2", "P3"]
    assert result.process_results[0].waiting_time == 0
    assert result.process_results[1].waiting_time == 4
    assert result.process_results[2].waiting_time == 6


def test_fcfs_adds_idle_segment_when_needed() -> None:
    processes = [
        ProcessInput("P1", 2, 3, 1, 0),
        ProcessInput("P2", 6, 2, 2, 1),
    ]

    result = run_fcfs(processes)

    assert result.segments[0].pid == "IDLE"
    assert result.segments[0].start_time == 0
    assert result.segments[0].end_time == 2
