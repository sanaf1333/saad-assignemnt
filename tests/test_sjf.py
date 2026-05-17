from algorithms.sjf import run_sjf
from models import ProcessInput


def test_sjf_picks_shortest_available_job() -> None:
    processes = [
        ProcessInput("P1", 0, 5, 2, 0),
        ProcessInput("P2", 1, 3, 1, 1),
        ProcessInput("P3", 2, 1, 3, 2),
    ]

    result = run_sjf(processes)

    assert [segment.pid for segment in result.segments] == ["P1", "P3", "P2"]
    waiting_by_pid = {item.pid: item.waiting_time for item in result.process_results}
    assert waiting_by_pid == {"P1": 0, "P2": 5, "P3": 3}
