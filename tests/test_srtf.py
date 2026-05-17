from algorithms.srtf import run_srtf
from models import ProcessInput


def test_srtf_preempts_for_shorter_remaining_time() -> None:
    processes = [
        ProcessInput("P1", 0, 5, 2, 0),
        ProcessInput("P2", 1, 3, 1, 1),
        ProcessInput("P3", 2, 1, 3, 2),
    ]

    result = run_srtf(processes)

    assert [segment.pid for segment in result.segments] == ["P1", "P2", "P3", "P2", "P1"]
    completion_by_pid = {item.pid: item.completion_time for item in result.process_results}
    waiting_by_pid = {item.pid: item.waiting_time for item in result.process_results}
    assert completion_by_pid == {"P1": 9, "P2": 5, "P3": 3}
    assert waiting_by_pid == {"P1": 4, "P2": 1, "P3": 0}
