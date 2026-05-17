---
goal: Complete implementation plan for a GUI-based Python CPU Scheduler Simulator and submission package for COMP 301 Section C
version: 1.0
date_created: 2026-05-17
last_updated: 2026-05-17
owner: Sana Fatima
status: Planned
tags: [feature, python, gui, operating-systems, scheduling, report, submission]
---

# Introduction

![Status: Planned](https://img.shields.io/badge/status-Planned-blue)

This plan defines the complete implementation of a GUI-based CPU Scheduler Simulator in Python for the COMP 301 class project. The output of this plan is a submission-ready project that includes a working desktop application, all five required CPU scheduling algorithms, educational visualizations, focused tests, a plagiarism-safe report, and a correctly packaged submission archive.

## 1. Requirements & Constraints

- **REQ-001**: Implement a Python GUI application that simulates CPU scheduling algorithms.
- **REQ-002**: Implement `FCFS` scheduling.
- **REQ-003**: Implement `SJF` scheduling.
- **REQ-004**: Implement `SRTF` scheduling.
- **REQ-005**: Implement `Priority Scheduling`.
- **REQ-006**: Implement `Round Robin` scheduling.
- **REQ-007**: Allow the user to enter process data including process identifier, arrival time, burst time, and priority.
- **REQ-008**: Allow the user to enter the time quantum used by `Round Robin`.
- **REQ-009**: Display per-process metrics including completion time, turnaround time, and waiting time.
- **REQ-010**: Display summary metrics including average waiting time and average turnaround time.
- **REQ-011**: Display execution order in a visible timeline or Gantt-chart-like area.
- **REQ-012**: Allow the user to run one selected algorithm at a time.
- **REQ-013**: Allow the user to compare all implemented algorithms using the same input set.
- **REQ-014**: Include educational guidance in the interface so the application can be used to explain algorithm behavior.
- **REQ-015**: Produce a submission-ready report with an introduction and sections describing the completed work.
- **REQ-016**: Include screenshots and sample runs in the report.
- **REQ-017**: Include group member metadata at the top of every Python source file.
- **REQ-018**: Package the final submission as a zip archive using the required naming convention.
- **REQ-019**: Ensure the implementation is original and remains below the plagiarism threshold.
- **REQ-020**: Ensure the GUI is user-friendly and visually organized because grading explicitly depends on usability.

- **ALG-001**: `FCFS` must schedule jobs in arrival order with deterministic tie-breaking by input order.
- **ALG-002**: `SJF` must be implemented as non-preemptive shortest job first unless the instructor explicitly states otherwise.
- **ALG-003**: `SRTF` must be implemented as preemptive shortest remaining time first.
- **ALG-004**: `Priority Scheduling` must define whether lower numeric value means higher priority and must apply that rule consistently across code, UI, and report.
- **ALG-005**: `Priority Scheduling` must be non-preemptive unless a preemptive version is explicitly selected as an extension feature.
- **ALG-006**: `Round Robin` must process the ready queue fairly using the configured time quantum.
- **ALG-007**: All algorithms must handle CPU idle periods when no process has arrived.
- **ALG-008**: All algorithms must handle simultaneous arrivals deterministically.
- **ALG-009**: All algorithms must reject invalid negative input values.

- **UIX-001**: The GUI must provide an input form, process table, algorithm selector, execution controls, results panel, and timeline panel.
- **UIX-002**: The GUI must expose clear validation errors for missing or invalid input values.
- **UIX-003**: The GUI must allow reset and rerun without restarting the application.
- **UIX-004**: The GUI must remain readable on a standard laptop display.
- **UIX-005**: The GUI must use consistent fonts, spacing, colors, and labels.

- **EDU-001**: The interface must explain what the selected algorithm does in simple educational language.
- **EDU-002**: The visualization must help a viewer understand queue progression and preemption behavior.
- **EDU-003**: The compare mode must make it easy to see differences between algorithms on the same process set.

- **TST-001**: Every algorithm must be validated against at least one deterministic sample case with expected metrics.
- **TST-002**: Edge cases must be tested, including idle CPU, simultaneous arrivals, identical burst values, and invalid quantum input.
- **TST-003**: A manual GUI verification checklist must be executed before submission.

- **DOC-001**: The report must not include raw source code because the assignment explicitly says code is not needed in the report.
- **DOC-002**: The report must explain the problem, design approach, algorithms, interface, results, and conclusion.
- **DOC-003**: The report must contain original wording and original screenshots.

- **CON-001**: The project must be implemented in Python.
- **CON-002**: The application must be feasible to build within the course project timeline.
- **CON-003**: The workspace currently contains only the assignment files, so all implementation files must be created from scratch.
- **CON-004**: The solution should prefer standard-library dependencies where possible to reduce setup risk.
- **CON-005**: The final project must be executable on the instructor's machine using simple steps.

- **GUD-001**: Use `Tkinter` as the GUI framework because it is included with Python and minimizes dependency risk.
- **GUD-002**: Separate scheduling logic from GUI code to improve correctness, debugging, and testability.
- **GUD-003**: Use deterministic tie-breaking rules across all algorithms and document them.
- **GUD-004**: Build correctness first, then visualization, then polish, then report.
- **GUD-005**: Keep file and folder names simple and submission-safe.

- **PAT-001**: Use a layered structure: data model -> scheduling engine -> metrics -> visualization -> GUI controller.
- **PAT-002**: Use immutable simulation input for each run so compare mode reuses identical process data.
- **PAT-003**: Represent each execution slice as a timeline segment with process id, start time, and end time.
- **PAT-004**: Store algorithm outputs in normalized result objects so tables and charts can reuse the same rendering code.

## 2. Implementation Steps

### Implementation Phase 1

- **GOAL-001**: Initialize the project structure, define the architecture, and create the reusable data model that all algorithms and GUI components will consume.

| Task | Description | Completed | Date |
|------|-------------|-----------|------|
| TASK-001 | Create the directory structure `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src`, `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests`, `/Users/sanafatima/Desktop/Practice/saad-assignemnt/assets`, `/Users/sanafatima/Desktop/Practice/saad-assignemnt/report`, and `/Users/sanafatima/Desktop/Practice/saad-assignemnt/dist`. |  |  |
| TASK-002 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/main.py` as the application entry point with group-member header comments at the top. |  |  |
| TASK-003 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/models.py` defining `ProcessInput`, `ExecutionSegment`, `ProcessResult`, and `SimulationResult` dataclasses. |  |  |
| TASK-004 | In `ProcessInput`, define fields `pid: str`, `arrival_time: int`, `burst_time: int`, `priority: int | None`, and `input_order: int`. |  |  |
| TASK-005 | In `ExecutionSegment`, define fields `pid: str`, `start_time: int`, and `end_time: int`. Use pid value `IDLE` for idle CPU slices. |  |  |
| TASK-006 | In `ProcessResult`, define fields `pid`, `arrival_time`, `burst_time`, `priority`, `completion_time`, `turnaround_time`, and `waiting_time`. |  |  |
| TASK-007 | In `SimulationResult`, define fields `algorithm_name`, `segments`, `process_results`, `average_waiting_time`, `average_turnaround_time`, and `notes`. |  |  |
| TASK-008 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/constants.py` containing labels, default colors, window dimensions, table headers, and the explicit priority rule `LOWER_NUMBER_HIGHER_PRIORITY = True`. |  |  |
| TASK-009 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/sample_data.py` containing at least three reproducible sample process sets for demos and report screenshots. |  |  |
| TASK-010 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/README.md` with setup, run, and packaging instructions. |  |  |

### Implementation Phase 2

- **GOAL-002**: Implement input validation, shared scheduling helpers, and metric calculations that all algorithms will reuse.

| Task | Description | Completed | Date |
|------|-------------|-----------|------|
| TASK-011 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/validation.py` with functions `validate_process_rows()` and `validate_time_quantum()`. |  |  |
| TASK-012 | Implement validation rules requiring non-empty process ids, non-negative arrival times, positive burst times, and non-negative priorities when priority scheduling is used. |  |  |
| TASK-013 | Implement `validate_time_quantum()` so `Round Robin` only accepts integer values greater than zero. |  |  |
| TASK-014 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/metrics.py` with `build_process_results()` and `compute_average_metrics()` functions. |  |  |
| TASK-015 | Implement `build_process_results()` to derive completion, turnaround, and waiting times from burst values and completed execution segments. |  |  |
| TASK-016 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/scheduler_utils.py` with helper functions for ready-queue filtering, tie-breaking, idle detection, and segment merging. |  |  |
| TASK-017 | Implement `merge_adjacent_segments()` to combine consecutive slices for the same process into a single segment for cleaner chart output. |  |  |
| TASK-018 | Implement a deterministic sort helper that resolves ties by arrival time, then burst time when applicable, then priority when applicable, then original input order. |  |  |
| TASK-019 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/errors.py` defining custom exceptions `ValidationError` and `SimulationError`. |  |  |

### Implementation Phase 3

- **GOAL-003**: Implement `FCFS` and `SJF` as verified non-preemptive algorithms with correct metrics and idle handling.

| Task | Description | Completed | Date |
|------|-------------|-----------|------|
| TASK-020 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/__init__.py` to export algorithm functions. |  |  |
| TASK-021 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/fcfs.py` with function `run_fcfs(processes: list[ProcessInput]) -> SimulationResult`. |  |  |
| TASK-022 | Implement `run_fcfs()` to schedule processes in arrival order using input order as the tie-breaker for simultaneous arrivals. |  |  |
| TASK-023 | Insert `IDLE` execution segments in `run_fcfs()` when the next process has not yet arrived. |  |  |
| TASK-024 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/sjf.py` with function `run_sjf(processes: list[ProcessInput]) -> SimulationResult`. |  |  |
| TASK-025 | Implement `run_sjf()` as non-preemptive shortest-job-first over the currently available ready processes. |  |  |
| TASK-026 | In `run_sjf()`, break ties by earlier arrival time and then by original input order. |  |  |
| TASK-027 | Ensure both algorithms return normalized `SimulationResult` objects using shared metric helpers. |  |  |

### Implementation Phase 4

- **GOAL-004**: Implement the preemptive algorithms `SRTF` and `Round Robin`, including accurate execution slicing and queue behavior.

| Task | Description | Completed | Date |
|------|-------------|-----------|------|
| TASK-028 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/srtf.py` with function `run_srtf(processes: list[ProcessInput]) -> SimulationResult`. |  |  |
| TASK-029 | Implement `run_srtf()` as a time-stepped or event-driven preemptive scheduler that always runs the process with the shortest remaining time among arrived processes. |  |  |
| TASK-030 | Ensure `run_srtf()` preempts the running process immediately when a newly arrived process has a shorter remaining burst time. |  |  |
| TASK-031 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/round_robin.py` with function `run_round_robin(processes: list[ProcessInput], quantum: int) -> SimulationResult`. |  |  |
| TASK-032 | Implement `run_round_robin()` with a FIFO ready queue and proper requeueing for incomplete processes after each quantum slice. |  |  |
| TASK-033 | Ensure `run_round_robin()` appends arriving processes to the ready queue in correct chronological order while the current quantum is running. |  |  |
| TASK-034 | Ensure both algorithms generate `ExecutionSegment` entries that can be merged only when adjacent slices belong to the same process without violating chronology. |  |  |

### Implementation Phase 5

- **GOAL-005**: Implement `Priority Scheduling`, create the algorithm registry, and enable compare-mode execution across all algorithms.

| Task | Description | Completed | Date |
|------|-------------|-----------|------|
| TASK-035 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/priority.py` with function `run_priority(processes: list[ProcessInput]) -> SimulationResult`. |  |  |
| TASK-036 | Implement `run_priority()` as non-preemptive priority scheduling with the explicit rule that lower numeric values represent higher priority. |  |  |
| TASK-037 | Break priority ties by earlier arrival time and then by original input order. |  |  |
| TASK-038 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/registry.py` mapping algorithm names to their runner functions and metadata such as `requires_quantum` and `description`. |  |  |
| TASK-039 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/compare.py` with function `run_all_algorithms(processes, quantum) -> list[SimulationResult]`. |  |  |
| TASK-040 | Implement `run_all_algorithms()` to clone the original input set and execute `FCFS`, `SJF`, `SRTF`, `Priority`, and `Round Robin` without mutating the shared source data. |  |  |
| TASK-041 | Add algorithm description text for each scheduler to support the educational panel in the GUI. |  |  |

### Implementation Phase 6

- **GOAL-006**: Build the full GUI interface and connect all scheduling logic to a polished, classroom-ready desktop application.

| Task | Description | Completed | Date |
|------|-------------|-----------|------|
| TASK-042 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/gui_app.py` containing the `SchedulerSimulatorApp` class. |  |  |
| TASK-043 | In `SchedulerSimulatorApp`, create the main window title, icon placeholder, geometry, and responsive frame layout. |  |  |
| TASK-044 | Create an input form with fields for `Process ID`, `Arrival Time`, `Burst Time`, and `Priority`, plus an `Add Process` button. |  |  |
| TASK-045 | Create a table widget showing all added processes and support selecting, editing, deleting, and clearing rows. |  |  |
| TASK-046 | Create a control panel with algorithm selector, time-quantum input, `Run`, `Compare All`, `Load Sample`, and `Reset` buttons. |  |  |
| TASK-047 | Create an educational description panel that updates when the algorithm selector changes. |  |  |
| TASK-048 | Create a results table showing per-process metrics for the latest simulation result. |  |  |
| TASK-049 | Create a summary panel displaying average waiting time and average turnaround time. |  |  |
| TASK-050 | Create a timeline canvas that renders the `ExecutionSegment` list as a color-coded Gantt-chart-like bar. |  |  |
| TASK-051 | Use a persistent color map so the same process keeps the same color across runs and compare mode. |  |  |
| TASK-052 | Render idle CPU segments in a neutral color and label them as `IDLE`. |  |  |
| TASK-053 | Create a compare-mode panel that displays one summary row per algorithm with average metrics and execution notes. |  |  |
| TASK-054 | Add form-level and modal error messages for invalid input, missing processes, and invalid quantum values. |  |  |
| TASK-055 | Wire `main.py` to instantiate `SchedulerSimulatorApp` and start the GUI event loop. |  |  |

### Implementation Phase 7

- **GOAL-007**: Improve the application specifically for full marks by adding educational clarity, demo readiness, and usability polish.

| Task | Description | Completed | Date |
|------|-------------|-----------|------|
| TASK-056 | Add a `Step Explanation` or `Notes` area that explains why the selected process ran when the result is displayed. |  |  |
| TASK-057 | Add tooltip-style helper text or a small legend explaining waiting time, turnaround time, and time quantum. |  |  |
| TASK-058 | Add at least one built-in sample dataset that highlights preemption differences between `SJF`, `SRTF`, and `Round Robin`. |  |  |
| TASK-059 | Add another built-in sample dataset that highlights priority ordering and simultaneous arrivals. |  |  |
| TASK-060 | Tune widget spacing, fonts, headings, and colors to produce a professional classroom-demo interface. |  |  |
| TASK-061 | Verify all labels use consistent terminology matching the report and the assignment sheet. |  |  |
| TASK-062 | Ensure the application can be demonstrated from launch to comparison view in under two minutes. |  |  |

### Implementation Phase 8

- **GOAL-008**: Add focused automated tests and a manual verification checklist that proves algorithm correctness and GUI readiness without overbuilding low-value tests.

| Task | Description | Completed | Date |
|------|-------------|-----------|------|
| TASK-063 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_fcfs.py` with deterministic test cases for normal execution and idle CPU behavior. |  |  |
| TASK-064 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_sjf.py` with deterministic test cases covering ready-queue selection and tie-breaking. |  |  |
| TASK-065 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_srtf.py` with deterministic test cases covering preemption and merged segment output. |  |  |
| TASK-066 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_priority.py` with deterministic test cases covering priority ordering and tie resolution. |  |  |
| TASK-067 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_round_robin.py` with deterministic test cases covering quantum slicing and queue rotation. |  |  |
| TASK-068 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_validation.py` with cases for negative values, missing ids, zero burst, and invalid quantum. |  |  |
| TASK-069 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_compare.py` verifying compare mode runs all five algorithms and preserves source input data. |  |  |
| TASK-070 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/report/manual_checklist.md` containing launch, data entry, algorithm run, compare mode, reset, sample load, and screenshot verification steps. |  |  |
| TASK-071 | Execute all automated tests and capture the pass result for inclusion in the report or README if appropriate. |  |  |

### Implementation Phase 9

- **GOAL-009**: Prepare the written report, screenshots, and final submission package exactly as required by the assignment.

| Task | Description | Completed | Date |
|------|-------------|-----------|------|
| TASK-072 | Create `/Users/sanafatima/Desktop/Practice/saad-assignemnt/report/report.md` as the source document for the final report. |  |  |
| TASK-073 | Write the report introduction explaining CPU scheduling, the purpose of simulation, and the objective of the project. |  |  |
| TASK-074 | Add a `Problem Statement` section describing the need to visualize and compare multiple CPU scheduling algorithms. |  |  |
| TASK-075 | Add a `Tools and Technologies` section stating Python and Tkinter, plus any minimal additional libraries if actually used. |  |  |
| TASK-076 | Add a `System Design` section describing the data model, algorithm modules, metrics module, and GUI module. |  |  |
| TASK-077 | Add an `Algorithms Implemented` section with one concise subsection each for `FCFS`, `SJF`, `SRTF`, `Priority`, and `Round Robin`. |  |  |
| TASK-078 | Add a `GUI Design` section with screenshots of the input form, result table, and Gantt chart. |  |  |
| TASK-079 | Add a `Results and Discussion` section using at least one shared sample input to compare outputs from all five algorithms. |  |  |
| TASK-080 | Add a `Conclusion` section describing learning outcomes and the usefulness of the simulator as an educational tool. |  |  |
| TASK-081 | Ensure the report contains no raw source code blocks longer than a tiny illustrative snippet, and preferably none at all. |  |  |
| TASK-082 | Export the report to `/Users/sanafatima/Desktop/Practice/saad-assignemnt/report/report.pdf` or another instructor-acceptable format before packaging. |  |  |
| TASK-083 | Capture final screenshots and save them under `/Users/sanafatima/Desktop/Practice/saad-assignemnt/assets/screenshots`. |  |  |
| TASK-084 | Create the final zip file in `/Users/sanafatima/Desktop/Practice/saad-assignemnt/dist/COMP301_<Student_names>_classProject_Sp26.zip`. |  |  |
| TASK-085 | Verify the zip file contains source files, report file, screenshots if needed, and does not include temporary caches or unrelated files. |  |  |

### Implementation Phase 10

- **GOAL-010**: Execute the final quality gate so the project is correct, original, demo-ready, and optimized for the marking criteria.

| Task | Description | Completed | Date |
|------|-------------|-----------|------|
| TASK-086 | Confirm that all five required algorithms are present in the GUI and runnable from the main interface. |  |  |
| TASK-087 | Confirm that the compare view includes all five required algorithms and uses the same process dataset for all results. |  |  |
| TASK-088 | Confirm that every Python source file begins with group-member metadata comments. |  |  |
| TASK-089 | Confirm that the priority rule is consistent in code, UI labels, README, and report. |  |  |
| TASK-090 | Confirm that the timeline visualization matches the computed metrics for at least two sample inputs by manual inspection. |  |  |
| TASK-091 | Confirm that the report wording is original, concise, and below the plagiarism threshold target. |  |  |
| TASK-092 | Confirm that the application launches from a clean terminal using a documented run command. |  |  |
| TASK-093 | Conduct a full practice demo from launch to compare mode and report any confusing steps, then fix them before submission. |  |  |
| TASK-094 | Submit the zip file on Moodle before the deadline and prepare the hard copy for the next class session. |  |  |

## 3. Alternatives

- **ALT-001**: Use `PySimpleGUI` for faster interface development. This is not chosen because assignment environments may not have the library installed and `Tkinter` reduces dependency risk.
- **ALT-002**: Use `PyQt` or `PySide` for a more advanced UI. This is not chosen because it increases installation complexity and is unnecessary for the grading criteria.
- **ALT-003**: Implement all algorithms directly inside a single GUI file. This is not chosen because it reduces testability and increases the chance of logic bugs.
- **ALT-004**: Skip compare mode and only run one algorithm at a time. This is not chosen because compare mode strongly improves the educational value and likely strengthens marks.
- **ALT-005**: Produce only textual output without a timeline. This is not chosen because the assignment explicitly values educational usefulness and GUI friendliness.
- **ALT-006**: Implement preemptive priority scheduling instead of non-preemptive priority scheduling. This is not chosen because the assignment names `Priority Scheduling` without specifying preemptive behavior, so the safer deterministic choice is non-preemptive with documentation.

## 4. Dependencies

- **DEP-001**: Python 3.10 or newer for clean type hints and dataclass support.
- **DEP-002**: `Tkinter`, available with most standard Python installations on desktop systems.
- **DEP-003**: `pytest` for automated test execution if tests are run using a standard test runner.
- **DEP-004**: A PDF export path for the final report, such as a word processor or Markdown-to-PDF workflow available on the local machine.
- **DEP-005**: The assignment specification file `/Users/sanafatima/Desktop/Practice/saad-assignemnt/classPrj_Spring2026.pdf` as the authoritative scope reference.

## 5. Files

- **FILE-001**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/main.py` - application entry point.
- **FILE-002**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/gui_app.py` - full GUI controller and layout.
- **FILE-003**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/models.py` - dataclasses for inputs and outputs.
- **FILE-004**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/constants.py` - UI labels, defaults, and configuration constants.
- **FILE-005**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/validation.py` - validation logic.
- **FILE-006**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/metrics.py` - metric computation helpers.
- **FILE-007**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/scheduler_utils.py` - shared scheduler helpers.
- **FILE-008**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/errors.py` - custom exceptions.
- **FILE-009**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/registry.py` - algorithm registry and metadata.
- **FILE-010**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/compare.py` - compare-mode execution logic.
- **FILE-011**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/sample_data.py` - reusable demo datasets.
- **FILE-012**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/__init__.py` - algorithm exports.
- **FILE-013**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/fcfs.py` - FCFS implementation.
- **FILE-014**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/sjf.py` - SJF implementation.
- **FILE-015**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/srtf.py` - SRTF implementation.
- **FILE-016**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/priority.py` - Priority Scheduling implementation.
- **FILE-017**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/src/algorithms/round_robin.py` - Round Robin implementation.
- **FILE-018**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_fcfs.py` - FCFS tests.
- **FILE-019**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_sjf.py` - SJF tests.
- **FILE-020**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_srtf.py` - SRTF tests.
- **FILE-021**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_priority.py` - Priority tests.
- **FILE-022**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_round_robin.py` - Round Robin tests.
- **FILE-023**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_validation.py` - validation tests.
- **FILE-024**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/tests/test_compare.py` - compare-mode tests.
- **FILE-025**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/report/report.md` - source report document.
- **FILE-026**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/report/report.pdf` - final report export.
- **FILE-027**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/report/manual_checklist.md` - manual verification checklist.
- **FILE-028**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/assets/screenshots` - GUI screenshots for the report.
- **FILE-029**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/README.md` - setup and usage instructions.
- **FILE-030**: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/plan/feature-scheduler-simulator-1.md` - implementation plan.

## 6. Testing

- **TEST-001**: Verify `FCFS` on a basic sample with staggered arrivals and confirm execution order, completion time, waiting time, and turnaround time.
- **TEST-002**: Verify `FCFS` inserts an `IDLE` segment when the CPU has no available process.
- **TEST-003**: Verify `SJF` chooses the shortest available burst at each non-preemptive selection point.
- **TEST-004**: Verify `SJF` tie-breaking remains deterministic for equal burst times.
- **TEST-005**: Verify `SRTF` preempts a running process when a shorter job arrives.
- **TEST-006**: Verify `SRTF` metrics remain correct after multiple preemptions.
- **TEST-007**: Verify `Priority Scheduling` chooses the highest-priority ready process using the documented numeric rule.
- **TEST-008**: Verify priority ties fall back to arrival time and then input order.
- **TEST-009**: Verify `Round Robin` splits execution into quantum-sized slices and requeues incomplete processes correctly.
- **TEST-010**: Verify `Round Robin` rejects non-positive quantum values.
- **TEST-011**: Verify compare mode returns exactly five results on the same source dataset.
- **TEST-012**: Verify validation rejects empty process id values.
- **TEST-013**: Verify validation rejects negative arrival, burst, and priority values.
- **TEST-014**: Verify the GUI prevents running the simulation when the process table is empty.
- **TEST-015**: Verify the GUI loads built-in sample data correctly.
- **TEST-016**: Verify the timeline canvas labels every segment and uses a visible idle label for idle periods.
- **TEST-017**: Verify the results table updates when switching between single-run mode and compare mode.
- **TEST-018**: Run the manual checklist from application launch through screenshot capture and final packaging.

## 7. Risks & Assumptions

- **RISK-001**: Ambiguity in `Priority Scheduling` behavior could cause grading confusion if the rule is not documented. Mitigation: explicitly use non-preemptive priority with lower-number-higher-priority labels in code, UI, and report.
- **RISK-002**: GUI work may consume too much time if started before algorithm correctness is stable. Mitigation: complete and test core algorithms first.
- **RISK-003**: A visually weak interface may reduce marks even if the logic is correct. Mitigation: allocate a dedicated polish phase and collect screenshots only after refinement.
- **RISK-004**: Copying tutorial wording or code patterns too closely may trigger plagiarism penalties. Mitigation: write original code structure and original report language.
- **RISK-005**: Last-minute packaging mistakes may result in incorrect submission contents. Mitigation: use a final quality gate and verify the zip contents before upload.
- **RISK-006**: Tkinter layout issues may appear on different screen sizes. Mitigation: test on a standard laptop resolution and avoid over-complex layouts.

- **ASSUMPTION-001**: Python is available on the target machine with Tkinter support enabled.
- **ASSUMPTION-002**: The instructor will accept a `Tkinter` desktop GUI as a valid Python GUI implementation.
- **ASSUMPTION-003**: Non-preemptive `Priority Scheduling` is acceptable unless otherwise clarified by the instructor.
- **ASSUMPTION-004**: The report may be prepared in Markdown first and then exported to PDF.
- **ASSUMPTION-005**: A focused automated test suite plus a manual GUI checklist provides sufficient verification for this class project.

## 8. Related Specifications / Further Reading

- `Assignment source`: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/classPrj_Spring2026.pdf`
- `Extracted assignment text`: `/Users/sanafatima/Desktop/Practice/saad-assignemnt/classPrj_Spring2026.txt`
- `Reference example mentioned in assignment`: https://www.linkedin.com/posts/hanin-tawfek_project-cpu-scheduling-simulator-activity-7342649688103272448-y7it
- `GUI learning reference mentioned in assignment`: https://realpython.com/pysimplegui-python/
