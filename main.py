import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque

# ==========================================
# OPERATING SYSTEM LAB SIMULATOR
# ==========================================

class OSLab:
    def __init__(self, root):
        self.root = root
        self.root.title("Operating System Lab Simulator")
        self.root.geometry("1150x760")
        self.root.minsize(900, 600)
        self.root.configure(bg="#edf2f7")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook.Tab", padding=(15, 9),
                        font=("Arial", 10, "bold"))
        style.configure("Treeview", rowheight=27,
                        font=("Arial", 10))
        style.configure("Treeview.Heading",
                        font=("Arial", 10, "bold"))

        header = tk.Frame(root, bg="#172554", height=90)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="OPERATING SYSTEM LAB",
            font=("Arial", 23, "bold"),
            bg="#172554", fg="white"
        ).pack(pady=(15, 3))

        tk.Label(
            header, text="Interactive Learning and Simulation",
            font=("Arial", 10),
            bg="#172554", fg="#bfdbfe"
        ).pack()

        self.tabs = ttk.Notebook(root)
        self.tabs.pack(fill="both", expand=True, padx=12, pady=12)

        self.cpu_tab = ttk.Frame(self.tabs)
        self.sync_tab = ttk.Frame(self.tabs)
        self.dead_tab = ttk.Frame(self.tabs)
        self.pm_tab = ttk.Frame(self.tabs)
        self.concept_tab = ttk.Frame(self.tabs)

        self.tabs.add(self.cpu_tab, text="CPU Scheduling")
        self.tabs.add(self.sync_tab, text="Synchronization")
        self.tabs.add(self.dead_tab, text="Deadlock")
        self.tabs.add(self.pm_tab, text="Process Management")
        self.tabs.add(self.concept_tab, text="OS Concepts")

        self.build_cpu()
        self.build_sync()
        self.build_deadlock()
        self.build_process_management()
        self.build_concepts()

    # ==========================================
    # 1. CPU SCHEDULING
    # ==========================================

    def build_cpu(self):
        tab = self.cpu_tab

        ttk.Label(
            tab, text="CPU Scheduling Simulator",
            font=("Arial", 17, "bold")
        ).pack(pady=10)

        controls = ttk.LabelFrame(
            tab, text="Scheduling Configuration", padding=10
        )
        controls.pack(fill="x", padx=12, pady=5)

        ttk.Label(controls, text="Scheduling Type:").grid(
            row=0, column=0, padx=5, pady=6, sticky="w"
        )

        self.mode = tk.StringVar(value="Non-Preemptive")

        self.mode_box = ttk.Combobox(
            controls, textvariable=self.mode,
            values=["Non-Preemptive", "Preemptive"],
            state="readonly", width=19
        )
        self.mode_box.grid(row=0, column=1, padx=5)
        self.mode_box.bind("<<ComboboxSelected>>",
                           self.update_algorithms)

        ttk.Label(controls, text="Algorithm:").grid(
            row=0, column=2, padx=5, sticky="w"
        )

        self.algorithm = tk.StringVar(value="FCFS")

        self.alg_box = ttk.Combobox(
            controls, textvariable=self.algorithm,
            state="readonly", width=19
        )
        self.alg_box.grid(row=0, column=3, padx=5)

        ttk.Label(controls, text="Time Quantum:").grid(
            row=0, column=4, padx=5
        )

        self.quantum = ttk.Entry(controls, width=8)
        self.quantum.insert(0, "2")
        self.quantum.grid(row=0, column=5, padx=5)

        self.update_algorithms()

        entry_frame = ttk.LabelFrame(
            tab, text="Add Process", padding=10
        )
        entry_frame.pack(fill="x", padx=12, pady=5)

        ttk.Label(entry_frame, text="Process ID:").grid(
            row=0, column=0, padx=5
        )
        self.pid_entry = ttk.Entry(entry_frame, width=12)
        self.pid_entry.insert(0, "P1")
        self.pid_entry.grid(row=0, column=1, padx=5)

        ttk.Label(entry_frame, text="Arrival Time:").grid(
            row=0, column=2, padx=5
        )
        self.at_entry = ttk.Entry(entry_frame, width=10)
        self.at_entry.insert(0, "0")
        self.at_entry.grid(row=0, column=3, padx=5)

        ttk.Label(entry_frame, text="Burst Time:").grid(
            row=0, column=4, padx=5
        )
        self.bt_entry = ttk.Entry(entry_frame, width=10)
        self.bt_entry.insert(0, "5")
        self.bt_entry.grid(row=0, column=5, padx=5)

        ttk.Button(
            entry_frame, text="Add Process",
            command=self.add_process
        ).grid(row=0, column=6, padx=5)

        ttk.Button(
            entry_frame, text="Load Sample",
            command=self.load_sample
        ).grid(row=0, column=7, padx=5)

        ttk.Button(
            entry_frame, text="Clear All",
            command=self.clear_processes
        ).grid(row=0, column=8, padx=5)

        table_frame = ttk.LabelFrame(
            tab, text="Process Table", padding=8
        )
        table_frame.pack(fill="x", padx=12, pady=5)

        columns = ("pid", "arrival", "burst")
        self.process_table = ttk.Treeview(
            table_frame, columns=columns,
            show="headings", height=4
        )

        for col, heading in [
            ("pid", "Process ID"),
            ("arrival", "Arrival Time"),
            ("burst", "Burst Time")
        ]:
            self.process_table.heading(col, text=heading)
            self.process_table.column(col, width=150, anchor="center")

        self.process_table.pack(fill="x")

        ttk.Button(
            tab, text="Run Scheduling",
            command=self.run_scheduling
        ).pack(pady=8)

        self.gantt_label = ttk.Label(
            tab, text="Gantt Chart will appear here",
            font=("Arial", 11, "bold")
        )
        self.gantt_label.pack(pady=4)

        self.gantt_canvas = tk.Canvas(
            tab, height=65, bg="white",
            highlightthickness=1,
            highlightbackground="#cbd5e1"
        )
        self.gantt_canvas.pack(fill="x", padx=15, pady=4)

        result_frame = ttk.LabelFrame(
            tab, text="Scheduling Results", padding=5
        )
        result_frame.pack(fill="both", expand=True,
                          padx=12, pady=5)

        result_cols = (
            "pid", "ct", "tat", "wt", "rt"
        )
        self.result_table = ttk.Treeview(
            result_frame, columns=result_cols,
            show="headings", height=5
        )

        headings = [
            ("pid", "Process"),
            ("ct", "Completion Time"),
            ("tat", "Turnaround Time"),
            ("wt", "Waiting Time"),
            ("rt", "Response Time")
        ]

        for col, heading in headings:
            self.result_table.heading(col, text=heading)
            self.result_table.column(
                col, width=140, anchor="center"
            )

        self.result_table.pack(fill="both", expand=True)

        self.average_label = ttk.Label(
            tab, text="Average Waiting Time: --   |   "
                      "Average Turnaround Time: --",
            font=("Arial", 10, "bold")
        )
        self.average_label.pack(pady=5)

        self.processes = []

    def update_algorithms(self, event=None):
        if self.mode.get() == "Non-Preemptive":
            options = ["FCFS", "SJF"]
        else:
            options = ["SRTF", "Round Robin"]

        self.alg_box["values"] = options
        self.algorithm.set(options[0])

    def add_process(self):
        pid = self.pid_entry.get().strip()

        try:
            arrival = int(self.at_entry.get())
            burst = int(self.bt_entry.get())

            if not pid:
                raise ValueError("Enter a process ID.")

            if arrival < 0 or burst <= 0:
                raise ValueError(
                    "Arrival must be 0 or more; burst must be positive."
                )

            if any(p["pid"] == pid for p in self.processes):
                raise ValueError("Process ID already exists.")

            self.processes.append({
                "pid": pid,
                "arrival": arrival,
                "burst": burst
            })

            self.process_table.insert(
                "", "end", values=(pid, arrival, burst)
            )

            self.pid_entry.delete(0, "end")
            self.pid_entry.insert(
                0, f"P{len(self.processes) + 1}"
            )
            self.at_entry.delete(0, "end")
            self.at_entry.insert(0, "0")
            self.bt_entry.delete(0, "end")
            self.bt_entry.insert(0, "5")

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def load_sample(self):
        self.clear_processes()

        sample = [
            ("P1", 0, 5),
            ("P2", 1, 3),
            ("P3", 2, 8),
            ("P4", 3, 2)
        ]

        for pid, arrival, burst in sample:
            self.processes.append({
                "pid": pid,
                "arrival": arrival,
                "burst": burst
            })
            self.process_table.insert(
                "", "end", values=(pid, arrival, burst)
            )

        self.pid_entry.delete(0, "end")
        self.pid_entry.insert(0, "P5")

    def clear_processes(self):
        self.processes = []

        for item in self.process_table.get_children():
            self.process_table.delete(item)

        for item in self.result_table.get_children():
            self.result_table.delete(item)

        self.gantt_canvas.delete("all")
        self.gantt_label.config(text="Gantt Chart will appear here")
        self.average_label.config(
            text="Average Waiting Time: --   |   "
                 "Average Turnaround Time: --"
        )

    def run_scheduling(self):
        if not self.processes:
            messagebox.showwarning(
                "No Processes",
                "Please add processes or click Load Sample."
            )
            return

        algo = self.algorithm.get()
        data = []

        for p in self.processes:
            data.append({
                "pid": p["pid"],
                "arrival": p["arrival"],
                "burst": p["burst"],
                "remaining": p["burst"],
                "first_start": None,
                "completion": 0
            })

        segments = []

        if algo == "FCFS":
            time = 0
            for p in sorted(
                data, key=lambda x: (x["arrival"], x["pid"])
            ):
                if time < p["arrival"]:
                    segments.append(("Idle", time, p["arrival"]))
                    time = p["arrival"]

                p["first_start"] = time
                start = time
                time += p["burst"]
                p["completion"] = time
                segments.append((p["pid"], start, time))

        elif algo == "SJF":
            time = 0
            done = set()

            while len(done) < len(data):
                available = [
                    p for p in data
                    if p["pid"] not in done
                    and p["arrival"] <= time
                ]

                if not available:
                    next_time = min(
                        p["arrival"] for p in data
                        if p["pid"] not in done
                    )
                    segments.append(("Idle", time, next_time))
                    time = next_time
                    continue

                p = min(
                    available,
                    key=lambda x: (x["burst"], x["arrival"])
                )

                p["first_start"] = time
                start = time
                time += p["burst"]
                p["completion"] = time
                segments.append((p["pid"], start, time))
                done.add(p["pid"])

        elif algo == "SRTF":
            time = 0
            completed = 0
            current_pid = None
            segment_start = 0

            while completed < len(data):
                available = [
                    p for p in data
                    if p["arrival"] <= time
                    and p["remaining"] > 0
                ]

                if not available:
                    if current_pid is not None:
                        segments.append(
                            (current_pid, segment_start, time)
                        )
                        current_pid = None

                    next_time = min(
                        p["arrival"] for p in data
                        if p["remaining"] > 0
                    )
                    segments.append(("Idle", time, next_time))
                    time = next_time
                    continue

                p = min(
                    available,
                    key=lambda x: (
                        x["remaining"], x["arrival"]
                    )
                )

                if current_pid != p["pid"]:
                    if current_pid is not None:
                        segments.append(
                            (current_pid, segment_start, time)
                        )
                    current_pid = p["pid"]
                    segment_start = time

                if p["first_start"] is None:
                    p["first_start"] = time

                p["remaining"] -= 1
                time += 1

                if p["remaining"] == 0:
                    p["completion"] = time
                    completed += 1

                    segments.append(
                        (current_pid, segment_start, time)
                    )
                    current_pid = None

        elif algo == "Round Robin":
            try:
                quantum = int(self.quantum.get())
                if quantum <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror(
                    "Invalid Quantum",
                    "Time quantum must be a positive integer."
                )
                return

            time = 0
            queue = deque()
            pending = sorted(
                data, key=lambda x: x["arrival"]
            )
            index = 0

            while index < len(pending) or queue:
                if not queue and index < len(pending):
                    if time < pending[index]["arrival"]:
                        segments.append(
                            ("Idle", time, pending[index]["arrival"])
                        )
                        time = pending[index]["arrival"]

                while (index < len(pending)
                       and pending[index]["arrival"] <= time):
                    queue.append(pending[index])
                    index += 1

                if not queue:
                    continue

                p = queue.popleft()

                if p["first_start"] is None:
                    p["first_start"] = time

                run_time = min(quantum, p["remaining"])
                start = time
                time += run_time
                p["remaining"] -= run_time
                segments.append((p["pid"], start, time))

                while (index < len(pending)
                       and pending[index]["arrival"] <= time):
                    queue.append(pending[index])
                    index += 1

                if p["remaining"] > 0:
                    queue.append(p)
                else:
                    p["completion"] = time

        self.show_results(data, segments)

    def show_results(self, data, segments):
        for item in self.result_table.get_children():
            self.result_table.delete(item)

        total_wt = 0
        total_tat = 0

        for p in data:
            ct = p["completion"]
            tat = ct - p["arrival"]
            wt = tat - p["burst"]
            rt = p["first_start"] - p["arrival"]

            total_wt += wt
            total_tat += tat

            self.result_table.insert(
                "", "end",
                values=(p["pid"], ct, tat, wt, rt)
            )

        count = len(data)
        self.average_label.config(
            text=f"Average Waiting Time: {total_wt/count:.2f}"
                 f"   |   Average Turnaround Time: "
                 f"{total_tat/count:.2f}"
        )

        self.gantt_label.config(
            text=f"Gantt Chart — {self.algorithm.get()}"
        )
        self.draw_gantt(segments)

    def draw_gantt(self, segments):
        canvas = self.gantt_canvas
        canvas.delete("all")

        if not segments:
            return

        canvas.update_idletasks()
        width = max(canvas.winfo_width(), 500)
        left = 20
        right = width - 20
        available_width = right - left
        total_time = max(s[2] for s in segments)

        if total_time <= 0:
            return

        scale = available_width / total_time
        y1, y2 = 12, 42

        for pid, start, end in segments:
            x1 = left + start * scale
            x2 = left + end * scale

            if pid == "Idle":
                color = "#cbd5e1"
            else:
                color = "#93c5fd"

            canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color, outline="#334155"
            )

            if x2 - x1 > 25:
                canvas.create_text(
                    (x1 + x2) / 2, (y1 + y2) / 2,
                    text=pid, font=("Arial", 9, "bold")
                )

            canvas.create_text(
                x1, 53, text=str(start),
                anchor="n", font=("Arial", 8)
            )

        canvas.create_text(
            left + total_time * scale, 53,
            text=str(total_time),
            anchor="n", font=("Arial", 8)
        )

    # ==========================================
    # 2. PROCESS SYNCHRONIZATION
    # ==========================================

    def build_sync(self):
        tab = self.sync_tab

        ttk.Label(
            tab, text="Process Synchronization",
            font=("Arial", 17, "bold")
        ).pack(pady=15)

        box = ttk.LabelFrame(
            tab, text="Semaphore Simulator", padding=15
        )
        box.pack(fill="x", padx=20, pady=10)

        self.sem_value = 1

        self.sem_label = ttk.Label(
            box, text="Semaphore Value: 1",
            font=("Arial", 13, "bold")
        )
        self.sem_label.pack(pady=8)

        ttk.Button(
            box, text="Wait (P)",
            command=self.sem_wait
        ).pack(side="left", padx=10)

        ttk.Button(
            box, text="Signal (V)",
            command=self.sem_signal
        ).pack(side="left", padx=10)

        ttk.Button(
            box, text="Reset Semaphore",
            command=self.sem_reset
        ).pack(side="left", padx=10)

        self.sem_output = tk.Text(
            tab, height=5, wrap="word",
            font=("Arial", 10)
        )
        self.sem_output.pack(fill="x", padx=20, pady=8)
        self.sem_output.insert(
            "end",
            "A semaphore controls access to shared resources.\n"
            "Wait requests access; Signal releases a resource.\n"
        )
        self.sem_output.config(state="disabled")

        info = ttk.LabelFrame(
            tab, text="Important Concepts", padding=12
        )
        info.pack(fill="both", expand=True, padx=20, pady=10)

        text = (
            "CRITICAL SECTION\n"
            "A part of a program where shared data is accessed.\n\n"
            "MUTUAL EXCLUSION\n"
            "Only one process can enter a protected critical "
            "section at a time.\n\n"
            "SEMAPHORE\n"
            "A synchronization mechanism used to control access "
            "to shared resources.\n\n"
            "PETERSON'S ALGORITHM\n"
            "A software solution for mutual exclusion between "
            "two processes. It uses flags and a turn variable."
        )
        ttk.Label(
            info, text=text, justify="left",
            font=("Arial", 11)
        ).pack(anchor="w")

    def log_semaphore(self, message):
        self.sem_output.config(state="normal")
        self.sem_output.insert("end", message + "\n")
        self.sem_output.see("end")
        self.sem_output.config(state="disabled")

    def sem_wait(self):
        if self.sem_value > 0:
            self.sem_value -= 1
            self.log_semaphore(
                "Wait: resource acquired successfully."
            )
        else:
            self.log_semaphore(
                "Wait: resource unavailable in this simplified demo."
            )
        self.sem_label.config(
            text=f"Semaphore Value: {self.sem_value}"
        )

    def sem_signal(self):
        self.sem_value += 1
        self.sem_label.config(
            text=f"Semaphore Value: {self.sem_value}"
        )
        self.log_semaphore("Signal: resource released.")

    def sem_reset(self):
        self.sem_value = 1
        self.sem_label.config(text="Semaphore Value: 1")
        self.log_semaphore("Semaphore reset to 1.")

    # ==========================================
    # 3. DEADLOCK
    # ==========================================

    def build_deadlock(self):
        tab = self.dead_tab

        ttk.Label(
            tab, text="Deadlock Demonstration",
            font=("Arial", 17, "bold")
        ).pack(pady=15)

        ttk.Label(
            tab,
            text="Deadlock occurs when processes wait indefinitely "
                 "for resources held by one another.",
            wraplength=800, justify="center"
        ).pack(pady=8)

        canvas = tk.Canvas(
            tab, width=650, height=240,
            bg="white", highlightthickness=1
        )
        canvas.pack(pady=10)

        canvas.create_rectangle(
            70, 60, 200, 115, fill="#bfdbfe"
        )
        canvas.create_text(
            135, 87, text="Process P1",
            font=("Arial", 11, "bold")
        )

        canvas.create_rectangle(
            440, 60, 570, 115, fill="#bbf7d0"
        )
        canvas.create_text(
            505, 87, text="Process P2",
            font=("Arial", 11, "bold")
        )

        canvas.create_oval(
            230, 155, 300, 205, fill="#fde68a"
        )
        canvas.create_text(265, 180, text="R1")

        canvas.create_oval(
            340, 155, 410, 205, fill="#fde68a"
        )
        canvas.create_text(375, 180, text="R2")

        canvas.create_line(
            200, 88, 265, 155, arrow="last",
            width=2
        )
        canvas.create_line(
            265, 205, 440, 88, arrow="last",
            width=2
        )
        canvas.create_line(
            440, 88, 375, 155, arrow="last",
            width=2
        )
        canvas.create_line(
            375, 205, 200, 88, arrow="last",
            width=2
        )

        ttk.Button(
            tab, text="Explain Deadlock Conditions",
            command=self.explain_deadlock
        ).pack(pady=10)

        self.dead_output = ttk.Label(
            tab, text="Click the button to view the explanation.",
            wraplength=850, justify="left"
        )
        self.dead_output.pack(padx=20, pady=10)

    def explain_deadlock(self):
        self.dead_output.config(
            text=(
                "The four necessary conditions for deadlock are:\n\n"
                "1. Mutual Exclusion: a resource can be used by "
                "only one process at a time.\n"
                "2. Hold and Wait: a process holds one resource "
                "while waiting for another.\n"
                "3. No Preemption: a resource cannot be forcibly "
                "taken away from its process.\n"
                "4. Circular Wait: processes form a circular chain "
                "of resource waiting.\n\n"
                "The diagram is an illustrative resource cycle; "
                "actual deadlock depends on resource allocation "
                "and waiting conditions."
            )
        )

    # ==========================================
    # 4. PROCESS MANAGEMENT
    # ==========================================

    def build_process_management(self):
        tab = self.pm_tab

        ttk.Label(
            tab, text="Process Management",
            font=("Arial", 17, "bold")
        ).pack(pady=15)

        canvas = tk.Canvas(
            tab, height=250, bg="white",
            highlightthickness=1
        )
        canvas.pack(fill="x", padx=20, pady=10)

        positions = {
            "New": (60, 70),
            "Ready": (250, 70),
            "Running": (440, 70),
            "Waiting": (440, 180),
            "Terminated": (650, 70)
        }

        for name, (x, y) in positions.items():
            canvas.create_rectangle(
                x, y, x + 110, y + 45,
                fill="#bfdbfe", outline="#1e3a8a", width=2
            )
            canvas.create_text(
                x + 55, y + 22,
                text=name, font=("Arial", 10, "bold")
            )

        canvas.create_line(170, 92, 250, 92, arrow="last", width=2)
        canvas.create_line(360, 92, 440, 92, arrow="last", width=2)
        canvas.create_line(550, 92, 650, 92, arrow="last", width=2)
        canvas.create_line(
            495, 115, 495, 180, arrow="last", width=2
        )
        canvas.create_line(
            440, 202, 305, 115, arrow="last", width=2
        )

        ttk.Label(
            tab, text="Select a Process State:",
            font=("Arial", 11, "bold")
        ).pack(pady=8)

        self.state_choice = tk.StringVar(value="Ready")

        state_box = ttk.Combobox(
            tab, textvariable=self.state_choice,
            values=[
                "New", "Ready", "Running",
                "Waiting", "Terminated"
            ],
            state="readonly", width=20
        )
        state_box.pack()
        state_box.bind(
            "<<ComboboxSelected>>", self.update_state_info
        )

        self.state_info = ttk.Label(
            tab, text="", wraplength=800,
            justify="center", font=("Arial", 11)
        )
        self.state_info.pack(padx=20, pady=20)
        self.update_state_info()

    def update_state_info(self, event=None):
        explanations = {
            "New": "New: The process is being created.",
            "Ready": "Ready: The process is waiting for CPU time.",
            "Running": "Running: The CPU is executing the process.",
            "Waiting": "Waiting: The process is waiting for an event "
                       "or I/O operation.",
            "Terminated": "Terminated: The process has finished execution."
        }
        self.state_info.config(
            text=explanations[self.state_choice.get()]
        )

    # ==========================================
    # 5. OS CONCEPTS
    # ==========================================

    def build_concepts(self):
        tab = self.concept_tab

        ttk.Label(
            tab, text="Operating System Concepts",
            font=("Arial", 17, "bold")
        ).pack(pady=15)

        concepts = {
            "Operating System":
                "System software that manages computer hardware "
                "and software resources. Example: Windows or Linux.",

            "Process":
                "A program that is currently executing. "
                "Example: a running browser.",

            "Thread":
                "A smaller unit of execution within a process. "
                "Threads can share process resources.",

            "CPU Scheduling":
                "The method used by the operating system to choose "
                "which ready process gets CPU time.",

            "Virtual Memory":
                "A memory-management technique that uses disk space "
                "to extend the available address space.",

            "Deadlock":
                "A situation where processes wait indefinitely "
                "for resources held by one another.",

            "Synchronization":
                "Coordination of processes or threads when they "
                "access shared resources."
        }

        frame = ttk.Frame(tab, padding=15)
        frame.pack(fill="both", expand=True)

        self.concept_choice = tk.StringVar(
            value="Operating System"
        )

        ttk.Label(
            frame, text="Choose a Concept:"
        ).pack(anchor="w", pady=5)

        box = ttk.Combobox(
            frame, textvariable=self.concept_choice,
            values=list(concepts.keys()),
            state="readonly", width=30
        )
        box.pack(anchor="w", pady=5)

        self.concept_text = tk.Text(
            frame, height=9, wrap="word",
            font=("Arial", 12), padx=12, pady=12
        )
        self.concept_text.pack(
            fill="both", expand=True, pady=15
        )

        def show_concept(event=None):
            self.concept_text.config(state="normal")
            self.concept_text.delete("1.0", "end")
            name = self.concept_choice.get()
            self.concept_text.insert(
                "end", name + "\n\n" + concepts[name]
            )
            self.concept_text.config(state="disabled")

        box.bind("<<ComboboxSelected>>", show_concept)
        show_concept()


# ==========================================
# START THE APPLICATION
# ==========================================

if __name__ == "__main__":
    root = tk.Tk()
    app = OSLab(root)
    root.mainloop()