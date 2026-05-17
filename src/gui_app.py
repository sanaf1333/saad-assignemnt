# Group members names:
# Roll Numbers:
# Session: Spring 2026
# Section: C

from __future__ import annotations

import sys
import tkinter as tk
from tkinter import messagebox, ttk

from compare import run_all_algorithms
from constants import (
    ALGORITHM_NAMES,
    APP_TITLE,
    IDLE_COLOR,
    IDLE_PID,
    PROCESS_COLORS,
    PROCESS_TABLE_COLUMNS,
    RESULT_TABLE_COLUMNS,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from errors import ValidationError
from models import ProcessInput, SimulationResult
from registry import ALGORITHM_REGISTRY
from sample_data import SAMPLE_DATASETS
from validation import parse_int, validate_process_rows, validate_time_quantum


class SchedulerSimulatorApp:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title(APP_TITLE)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.minsize(1200, 800)

        self.processes: list[ProcessInput] = []
        self.next_input_order = 0
        self.pid_colors: dict[str, str] = {}
        self._suspend_tree_selection_handler = False

        self.algorithm_var = tk.StringVar(value=ALGORITHM_NAMES[0])
        self.quantum_var = tk.StringVar(value="2")
        self.sample_var = tk.StringVar(value=list(SAMPLE_DATASETS.keys())[0])
        self.summary_var = tk.StringVar(value="No simulation has been run yet.")
        self.description_var = tk.StringVar()

        self.pid_entry: ttk.Entry
        self.arrival_entry: ttk.Entry
        self.burst_entry: ttk.Entry
        self.priority_entry: ttk.Entry
        self.process_tree: ttk.Treeview
        self.results_tree: ttk.Treeview
        self.compare_tree: ttk.Treeview
        self.timeline_canvas: tk.Canvas

        self._configure_styles()
        self._build_layout()
        self._update_description()
        self.root.after_idle(self.pid_entry.focus_set)

    def _configure_styles(self) -> None:
        style = ttk.Style()
        if sys.platform != "darwin":
            try:
                style.theme_use("clam")
            except tk.TclError:
                pass

        style.configure("Header.TLabel", font=("Arial", 13, "bold"))
        style.configure("Accent.TButton", padding=6)

    def _build_layout(self) -> None:
        root_frame = ttk.Frame(self.root, padding=12)
        root_frame.pack(fill=tk.BOTH, expand=True)
        root_frame.columnconfigure(0, weight=2)
        root_frame.columnconfigure(1, weight=3)
        root_frame.rowconfigure(0, weight=1)

        left_frame = ttk.Frame(root_frame)
        left_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        right_frame = ttk.Frame(root_frame)
        right_frame.grid(row=0, column=1, sticky="nsew")

        for frame in (left_frame, right_frame):
            frame.columnconfigure(0, weight=1)

        self._build_input_panel(left_frame)
        self._build_process_panel(left_frame)
        self._build_controls_panel(left_frame)

        self._build_summary_panel(right_frame)
        self._build_results_panel(right_frame)
        self._build_compare_panel(right_frame)
        self._build_timeline_panel(right_frame)

    def _make_entry(self, parent: tk.Misc) -> ttk.Entry:
        return ttk.Entry(parent)

    def _make_button(self, parent: tk.Misc, text: str, command: object) -> ttk.Button:
        return ttk.Button(parent, text=text, command=command, takefocus=False)

    def _bind_entry_navigation(self) -> None:
        self.pid_entry.bind("<Return>", lambda _event: self.arrival_entry.focus_set())
        self.arrival_entry.bind("<Return>", lambda _event: self.burst_entry.focus_set())
        self.burst_entry.bind("<Return>", lambda _event: self.priority_entry.focus_set())
        self.priority_entry.bind("<Return>", lambda _event: self.add_process())

    def _build_input_panel(self, parent: ttk.Frame) -> None:
        frame = ttk.LabelFrame(parent, text="Process Input", padding=10)
        frame.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        for column in range(2):
            frame.columnconfigure(column, weight=1)

        ttk.Label(frame, text="Process ID").grid(row=0, column=0, sticky="w")
        self.pid_entry = self._make_entry(frame)
        self.pid_entry.grid(row=1, column=0, sticky="ew", padx=(0, 6), pady=(0, 8))

        ttk.Label(frame, text="Arrival Time").grid(row=0, column=1, sticky="w")
        self.arrival_entry = self._make_entry(frame)
        self.arrival_entry.grid(row=1, column=1, sticky="ew", pady=(0, 8))

        ttk.Label(frame, text="Burst Time").grid(row=2, column=0, sticky="w")
        self.burst_entry = self._make_entry(frame)
        self.burst_entry.grid(row=3, column=0, sticky="ew", padx=(0, 6), pady=(0, 8))

        ttk.Label(frame, text="Priority").grid(row=2, column=1, sticky="w")
        self.priority_entry = self._make_entry(frame)
        self.priority_entry.grid(row=3, column=1, sticky="ew", pady=(0, 8))

        self._bind_entry_navigation()

        buttons = ttk.Frame(frame)
        buttons.grid(row=4, column=0, columnspan=2, sticky="ew")
        buttons.columnconfigure((0, 1, 2, 3), weight=1)

        self._make_button(buttons, "Add Process", self.add_process).grid(row=0, column=0, sticky="ew", padx=(0, 4))
        self._make_button(buttons, "Update Selected", self.update_selected_process).grid(row=0, column=1, sticky="ew", padx=4)
        self._make_button(buttons, "Delete Selected", self.delete_selected_process).grid(row=0, column=2, sticky="ew", padx=4)
        self._make_button(buttons, "Clear Form", lambda: self.clear_form(focus_pid=True)).grid(
            row=0,
            column=3,
            sticky="ew",
            padx=(4, 0),
        )

    def _build_process_panel(self, parent: ttk.Frame) -> None:
        frame = ttk.LabelFrame(parent, text="Processes", padding=10)
        frame.grid(row=1, column=0, sticky="nsew", pady=(0, 8))
        parent.rowconfigure(1, weight=1)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)

        self.process_tree = ttk.Treeview(frame, columns=PROCESS_TABLE_COLUMNS, show="headings", height=10, takefocus=False)
        headings = {
            "pid": "PID",
            "arrival": "Arrival",
            "burst": "Burst",
            "priority": "Priority",
        }
        for column in PROCESS_TABLE_COLUMNS:
            self.process_tree.heading(column, text=headings[column])
            self.process_tree.column(column, width=90, anchor=tk.CENTER)

        self.process_tree.grid(row=0, column=0, sticky="nsew")
        self.process_tree.bind("<Double-1>", self.on_process_selected)

        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.process_tree.yview)
        self.process_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns")

        self._make_button(frame, "Clear All Processes", self.clear_all_processes).grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(8, 0),
        )

    def _build_controls_panel(self, parent: ttk.Frame) -> None:
        frame = ttk.LabelFrame(parent, text="Simulation Controls", padding=10)
        frame.grid(row=2, column=0, sticky="ew")
        for column in range(2):
            frame.columnconfigure(column, weight=1)

        ttk.Label(frame, text="Algorithm").grid(row=0, column=0, sticky="w")
        selector = ttk.Combobox(frame, textvariable=self.algorithm_var, values=ALGORITHM_NAMES, state="readonly")
        selector.grid(row=1, column=0, sticky="ew", padx=(0, 6), pady=(0, 8))
        selector.bind("<<ComboboxSelected>>", lambda _event: self._update_description())

        ttk.Label(frame, text="Time Quantum").grid(row=0, column=1, sticky="w")
        quantum_entry = self._make_entry(frame)
        quantum_entry.configure(textvariable=self.quantum_var)
        quantum_entry.grid(row=1, column=1, sticky="ew", pady=(0, 8))

        ttk.Label(frame, text="Sample Dataset").grid(row=2, column=0, sticky="w")
        samples = ttk.Combobox(frame, textvariable=self.sample_var, values=list(SAMPLE_DATASETS.keys()), state="readonly")
        samples.grid(row=3, column=0, sticky="ew", padx=(0, 6), pady=(0, 8))

        self._make_button(frame, "Load Sample", self.load_sample).grid(row=3, column=1, sticky="ew", pady=(0, 8))

        ttk.Label(frame, text="Algorithm Notes", style="Header.TLabel").grid(row=4, column=0, columnspan=2, sticky="w")
        ttk.Label(frame, textvariable=self.description_var, wraplength=420, justify=tk.LEFT).grid(
            row=5,
            column=0,
            columnspan=2,
            sticky="ew",
            pady=(2, 10),
        )

        buttons = ttk.Frame(frame)
        buttons.grid(row=6, column=0, columnspan=2, sticky="ew")
        buttons.columnconfigure((0, 1), weight=1)
        self._make_button(buttons, "Run Selected", self.run_selected_algorithm).grid(row=0, column=0, sticky="ew", padx=(0, 4))
        self._make_button(buttons, "Compare All", self.run_compare_all).grid(row=0, column=1, sticky="ew", padx=(4, 0))

    def _build_summary_panel(self, parent: ttk.Frame) -> None:
        frame = ttk.LabelFrame(parent, text="Summary", padding=10)
        frame.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        ttk.Label(frame, textvariable=self.summary_var, wraplength=760, justify=tk.LEFT).pack(fill=tk.X)

    def _build_results_panel(self, parent: ttk.Frame) -> None:
        frame = ttk.LabelFrame(parent, text="Per-Process Results", padding=10)
        frame.grid(row=1, column=0, sticky="nsew", pady=(0, 8))
        parent.rowconfigure(1, weight=1)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)

        self.results_tree = ttk.Treeview(frame, columns=RESULT_TABLE_COLUMNS, show="headings", height=8, takefocus=False)
        headings = {
            "pid": "PID",
            "arrival": "Arrival",
            "burst": "Burst",
            "priority": "Priority",
            "completion": "Completion",
            "turnaround": "Turnaround",
            "waiting": "Waiting",
        }
        for column in RESULT_TABLE_COLUMNS:
            self.results_tree.heading(column, text=headings[column])
            self.results_tree.column(column, width=100, anchor=tk.CENTER)
        self.results_tree.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns")

    def _build_compare_panel(self, parent: ttk.Frame) -> None:
        frame = ttk.LabelFrame(parent, text="Algorithm Comparison", padding=10)
        frame.grid(row=2, column=0, sticky="nsew", pady=(0, 8))
        parent.rowconfigure(2, weight=1)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)

        columns = ("algorithm", "avg_waiting", "avg_turnaround", "notes")
        self.compare_tree = ttk.Treeview(frame, columns=columns, show="headings", height=6, takefocus=False)
        self.compare_tree.heading("algorithm", text="Algorithm")
        self.compare_tree.heading("avg_waiting", text="Avg Waiting")
        self.compare_tree.heading("avg_turnaround", text="Avg Turnaround")
        self.compare_tree.heading("notes", text="Notes")
        self.compare_tree.column("algorithm", width=120, anchor=tk.CENTER)
        self.compare_tree.column("avg_waiting", width=120, anchor=tk.CENTER)
        self.compare_tree.column("avg_turnaround", width=140, anchor=tk.CENTER)
        self.compare_tree.column("notes", width=360, anchor=tk.W)
        self.compare_tree.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.compare_tree.yview)
        self.compare_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns")

    def _build_timeline_panel(self, parent: ttk.Frame) -> None:
        frame = ttk.LabelFrame(parent, text="Timeline / Gantt Chart", padding=10)
        frame.grid(row=3, column=0, sticky="nsew")
        parent.rowconfigure(3, weight=1)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)

        self.timeline_canvas = tk.Canvas(
            frame,
            bg="white",
            height=220,
            highlightthickness=1,
            highlightbackground="#D1D5DB",
        )
        self.timeline_canvas.grid(row=0, column=0, sticky="nsew")

    def _update_description(self) -> None:
        algorithm_name = self.algorithm_var.get()
        self.description_var.set(ALGORITHM_REGISTRY[algorithm_name]["description"])

    def run(self) -> None:
        self.root.mainloop()

    def _clear_entry_fields(self) -> None:
        for entry in (self.pid_entry, self.arrival_entry, self.burst_entry, self.priority_entry):
            entry.delete(0, tk.END)

    def clear_form(self, clear_selection: bool = True, focus_pid: bool = False) -> None:
        self._clear_entry_fields()
        if clear_selection:
            current_selection = self.process_tree.selection()
            if current_selection:
                self._suspend_tree_selection_handler = True
                try:
                    self.process_tree.selection_remove(current_selection)
                finally:
                    self._suspend_tree_selection_handler = False
        if focus_pid:
            self.pid_entry.focus_set()

    def _read_form_process(self) -> ProcessInput:
        pid = self.pid_entry.get().strip()
        if not pid:
            raise ValidationError("Process ID is required.")

        arrival = parse_int(self.arrival_entry.get(), "Arrival time")
        burst = parse_int(self.burst_entry.get(), "Burst time")

        priority_raw = self.priority_entry.get().strip()
        priority = parse_int(priority_raw, "Priority") if priority_raw else None

        return ProcessInput(
            pid=pid,
            arrival_time=arrival,
            burst_time=burst,
            priority=priority,
            input_order=self.next_input_order,
        )

    def add_process(self) -> None:
        try:
            process = self._read_form_process()
            self.processes.append(process)
            self.next_input_order += 1
            self._refresh_process_tree()
            self._assign_color(process.pid)
            self.clear_form(focus_pid=False)
        except ValidationError as exc:
            messagebox.showerror("Invalid Process", str(exc))

    def on_process_selected(self, _event: object) -> None:
        if self._suspend_tree_selection_handler:
            return

        selection = self.process_tree.selection()
        if not selection:
            return

        values = self.process_tree.item(selection[0], "values")
        self._clear_entry_fields()
        self.pid_entry.insert(0, values[0])
        self.arrival_entry.insert(0, values[1])
        self.burst_entry.insert(0, values[2])
        if values[3] != "-":
            self.priority_entry.insert(0, values[3])
        self.pid_entry.focus_set()

    def update_selected_process(self) -> None:
        selection = self.process_tree.selection()
        if not selection:
            messagebox.showinfo("Update Process", "Select a process row to update.")
            return

        try:
            updated = self._read_form_process()
        except ValidationError as exc:
            messagebox.showerror("Invalid Process", str(exc))
            return

        target_pid = self.process_tree.item(selection[0], "values")[0]
        for index, process in enumerate(self.processes):
            if process.pid == target_pid and process.input_order == self._get_tree_input_order(selection[0]):
                updated.input_order = process.input_order
                self.processes[index] = updated
                break
        else:
            messagebox.showerror("Update Failed", "Could not find the selected process.")
            return

        self._assign_color(updated.pid)
        self._refresh_process_tree()
        self.clear_form(focus_pid=False)

    def _get_tree_input_order(self, item_id: str) -> int:
        return int(self.process_tree.item(item_id, "tags")[0])

    def delete_selected_process(self) -> None:
        selection = self.process_tree.selection()
        if not selection:
            messagebox.showinfo("Delete Process", "Select a process row to delete.")
            return

        target_order = self._get_tree_input_order(selection[0])
        self.processes = [process for process in self.processes if process.input_order != target_order]
        self._refresh_process_tree()
        self.clear_form(focus_pid=False)

    def clear_all_processes(self) -> None:
        self.processes.clear()
        self.next_input_order = 0
        self._refresh_process_tree()
        self._clear_results()
        self.clear_form(focus_pid=True)

    def load_sample(self) -> None:
        dataset_name = self.sample_var.get()
        self.processes = []
        self.next_input_order = 0

        for sample in SAMPLE_DATASETS[dataset_name]:
            process = ProcessInput(
                pid=sample.pid,
                arrival_time=sample.arrival_time,
                burst_time=sample.burst_time,
                priority=sample.priority,
                input_order=self.next_input_order,
            )
            self.processes.append(process)
            self._assign_color(process.pid)
            self.next_input_order += 1

        self._refresh_process_tree()
        self._clear_results()
        self.clear_form(focus_pid=False)

    def _refresh_process_tree(self) -> None:
        for item in self.process_tree.get_children():
            self.process_tree.delete(item)

        for process in sorted(self.processes, key=lambda item: item.input_order):
            priority = process.priority if process.priority is not None else "-"
            self.process_tree.insert(
                "",
                tk.END,
                values=(process.pid, process.arrival_time, process.burst_time, priority),
                tags=(str(process.input_order),),
            )

    def _get_validated_processes(self, require_priority: bool) -> list[ProcessInput]:
        return validate_process_rows(self.processes, require_priority=require_priority)

    def run_selected_algorithm(self) -> None:
        algorithm_name = self.algorithm_var.get()
        metadata = ALGORITHM_REGISTRY[algorithm_name]

        try:
            processes = self._get_validated_processes(require_priority=(algorithm_name == "Priority"))
            if metadata["requires_quantum"]:
                quantum = validate_time_quantum(self.quantum_var.get())
                result = metadata["runner"](processes, quantum)
            else:
                result = metadata["runner"](processes)
        except (ValidationError, ValueError) as exc:
            messagebox.showerror("Simulation Error", str(exc))
            return

        self._render_single_result(result)

    def run_compare_all(self) -> None:
        try:
            processes = self._get_validated_processes(require_priority=True)
            quantum = validate_time_quantum(self.quantum_var.get())
            results = run_all_algorithms(processes, quantum)
        except (ValidationError, ValueError) as exc:
            messagebox.showerror("Compare Error", str(exc))
            return

        for item in self.compare_tree.get_children():
            self.compare_tree.delete(item)

        for result in results:
            self.compare_tree.insert(
                "",
                tk.END,
                values=(
                    result.algorithm_name,
                    f"{result.average_waiting_time:.2f}",
                    f"{result.average_turnaround_time:.2f}",
                    result.notes,
                ),
            )

        self._render_single_result(results[0], summary_prefix="Compare mode completed. Showing FCFS timeline as the reference view.")

    def _render_single_result(self, result: SimulationResult, summary_prefix: str | None = None) -> None:
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)

        for process_result in result.process_results:
            priority = process_result.priority if process_result.priority is not None else "-"
            self.results_tree.insert(
                "",
                tk.END,
                values=(
                    process_result.pid,
                    process_result.arrival_time,
                    process_result.burst_time,
                    priority,
                    process_result.completion_time,
                    process_result.turnaround_time,
                    process_result.waiting_time,
                ),
            )

        summary = (
            f"{result.algorithm_name} completed. "
            f"Average waiting time: {result.average_waiting_time:.2f}. "
            f"Average turnaround time: {result.average_turnaround_time:.2f}. "
            f"{result.notes}"
        )
        if summary_prefix:
            summary = f"{summary_prefix} {summary}"
        self.summary_var.set(summary)
        self._draw_timeline(result)

    def _draw_timeline(self, result: SimulationResult) -> None:
        self.timeline_canvas.delete("all")

        if not result.segments:
            return

        width = max(self.timeline_canvas.winfo_width(), 700)
        margin_x = 30
        margin_y = 60
        total_time = result.segments[-1].end_time
        usable_width = width - (2 * margin_x)
        unit_width = usable_width / max(total_time, 1)

        self.timeline_canvas.create_text(
            margin_x,
            20,
            text=f"{result.algorithm_name} Timeline",
            anchor="w",
            font=("Arial", 14, "bold"),
        )

        for segment in result.segments:
            x1 = margin_x + (segment.start_time * unit_width)
            x2 = margin_x + (segment.end_time * unit_width)
            y1 = margin_y
            y2 = margin_y + 60
            color = self._get_process_color(segment.pid)

            self.timeline_canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="#334155")
            self.timeline_canvas.create_text((x1 + x2) / 2, y1 + 20, text=segment.pid, font=("Arial", 10, "bold"))
            self.timeline_canvas.create_text(x1, y2 + 18, text=str(segment.start_time), anchor="center")
            self.timeline_canvas.create_text(x2, y2 + 18, text=str(segment.end_time), anchor="center")

        legend_y = y2 + 50
        self.timeline_canvas.create_text(
            margin_x,
            legend_y,
            anchor="w",
            text="Legend: lower priority number = higher priority, IDLE = CPU waiting for the next arrival.",
            font=("Arial", 10),
        )

    def _clear_results(self) -> None:
        for tree in (self.results_tree, self.compare_tree):
            for item in tree.get_children():
                tree.delete(item)
        self.timeline_canvas.delete("all")
        self.summary_var.set("No simulation has been run yet.")

    def _assign_color(self, pid: str) -> None:
        if pid == IDLE_PID or pid in self.pid_colors:
            return
        color = PROCESS_COLORS[len(self.pid_colors) % len(PROCESS_COLORS)]
        self.pid_colors[pid] = color

    def _get_process_color(self, pid: str) -> str:
        if pid == IDLE_PID:
            return IDLE_COLOR
        self._assign_color(pid)
        return self.pid_colors[pid]
