# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

from algorithms import run_fcfs, run_priority, run_round_robin, run_sjf, run_srtf
from constants import ALGORITHM_DESCRIPTIONS

ALGORITHM_REGISTRY = {
    "FCFS": {
        "runner": run_fcfs,
        "requires_quantum": False,
        "description": ALGORITHM_DESCRIPTIONS["FCFS"],
    },
    "SJF": {
        "runner": run_sjf,
        "requires_quantum": False,
        "description": ALGORITHM_DESCRIPTIONS["SJF"],
    },
    "SRTF": {
        "runner": run_srtf,
        "requires_quantum": False,
        "description": ALGORITHM_DESCRIPTIONS["SRTF"],
    },
    "Priority": {
        "runner": run_priority,
        "requires_quantum": False,
        "description": ALGORITHM_DESCRIPTIONS["Priority"],
    },
    "Round Robin": {
        "runner": run_round_robin,
        "requires_quantum": True,
        "description": ALGORITHM_DESCRIPTIONS["Round Robin"],
    },
}
