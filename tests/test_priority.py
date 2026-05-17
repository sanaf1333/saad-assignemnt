from algorithms.priority import run_priority
from models import ProcessInput


def test_priority_uses_lower_number_as_higher_priority() -> None:
    processes = [
        ProcessInput("P1", 0, 4, 3, 0),
        ProcessInput("P2", 0, 3, 1, 1),
        ProcessInput("P3", 1, 2, 2, 2),
    ]

    result = run_priority(processes)

    assert [segment.pid for segment in result.segments] == ["P2", "P3", "P1"]
    waiting_by_pid = {item.pid: item.waiting_time for item in result.process_results}
    assert waiting_by_pid == {"P1": 5, "P2": 0, "P3": 2}
