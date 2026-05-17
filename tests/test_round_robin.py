from algorithms.round_robin import run_round_robin
from models import ProcessInput


def test_round_robin_rotates_ready_queue() -> None:
    processes = [
        ProcessInput("P1", 0, 5, 2, 0),
        ProcessInput("P2", 1, 3, 1, 1),
        ProcessInput("P3", 2, 1, 3, 2),
    ]

    result = run_round_robin(processes, quantum=2)

    assert [segment.pid for segment in result.segments] == ["P1", "P2", "P3", "P1", "P2", "P1"]
    completion_by_pid = {item.pid: item.completion_time for item in result.process_results}
    assert completion_by_pid == {"P1": 9, "P2": 8, "P3": 5}
