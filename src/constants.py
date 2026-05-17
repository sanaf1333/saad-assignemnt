# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

APP_TITLE = "CPU Scheduler Simulator"
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 900
IDLE_PID = "IDLE"

LOWER_NUMBER_HIGHER_PRIORITY = True

ALGORITHM_NAMES = [
    "FCFS",
    "SJF",
    "SRTF",
    "Priority",
    "Round Robin",
]

PROCESS_TABLE_COLUMNS = ("pid", "arrival", "burst", "priority")
RESULT_TABLE_COLUMNS = (
    "pid",
    "arrival",
    "burst",
    "priority",
    "completion",
    "turnaround",
    "waiting",
)

PROCESS_COLORS = [
    "#4F46E5",
    "#0EA5E9",
    "#10B981",
    "#F59E0B",
    "#EF4444",
    "#8B5CF6",
    "#14B8A6",
    "#EC4899",
    "#84CC16",
    "#F97316",
]

IDLE_COLOR = "#CBD5E1"

ALGORITHM_DESCRIPTIONS = {
    "FCFS": "First-Come-First-Served runs processes in arrival order without preemption.",
    "SJF": "Shortest Job First chooses the shortest burst among the processes that have already arrived.",
    "SRTF": "Shortest Remaining Time First is the preemptive version of SJF and can switch when a shorter job arrives.",
    "Priority": "Priority Scheduling runs the highest-priority ready process first. Lower numeric values mean higher priority.",
    "Round Robin": "Round Robin shares CPU time fairly by rotating through the ready queue using a time quantum.",
}
