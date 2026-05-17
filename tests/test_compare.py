from compare import run_all_algorithms
from models import ProcessInput


def test_compare_mode_runs_all_algorithms_without_mutating_input() -> None:
    processes = [
        ProcessInput("P1", 0, 5, 2, 0),
        ProcessInput("P2", 1, 3, 1, 1),
        ProcessInput("P3", 2, 1, 3, 2),
    ]
    original_snapshot = [(item.pid, item.arrival_time, item.burst_time, item.priority, item.input_order) for item in processes]

    results = run_all_algorithms(processes, quantum=2)

    assert [result.algorithm_name for result in results] == ["FCFS", "SJF", "SRTF", "Priority", "Round Robin"]
    assert [(item.pid, item.arrival_time, item.burst_time, item.priority, item.input_order) for item in processes] == original_snapshot
