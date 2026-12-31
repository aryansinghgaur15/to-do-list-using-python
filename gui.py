
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from task_manager import TaskManager


class TodoGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("To-Do List Application V4.0")
        self.root.geometry("1050x650")
        self.root.minsize(850, 550)
        self.root.configure(bg="#F4F6FA")

        self.manager = TaskManager()
        self.selected_task_id = None

        self.create_styles()
        self.create_header()
        self.create_dashboard()
        self.create_task_form()
        self.create_search_filter()
        self.create_task_table()
        self.create_action_buttons()

        self.refresh_tasks()

    # Configure application styles
    def create_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#263238",
            rowheight=35,
            fieldbackground="white",
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#E8EDF5",
            foreground="#263238",
            font=("Arial", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#DCE8FF")],
            foreground=[("selected", "#172B4D")]
        )

    # Application header
    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#1E293B",
            height=75
        )
        header.pack(fill="x")

        tk.Label(
            header,
            text="MY TO-DO MANAGER",
            bg="#1E293B",
            fg="white",
            font=("Arial", 20, "bold")
        ).pack(side="left", padx=25, pady=20)

        tk.Label(
            header,
            text="Version 4.0",
            bg="#1E293B",
            fg="#93C5FD",
            font=("Arial", 10)
        ).pack(side="right", padx=25)

    # Dashboard statistics
    def create_dashboard(self):

        dashboard = tk.Frame(
            self.root,
            bg="#F4F6FA"
        )
        dashboard.pack(fill="x", padx=20, pady=15)

        self.total_label = self.create_stat_card(
            dashboard, "Total Tasks", "0", "#2563EB"
        )

        self.completed_label = self.create_stat_card(
            dashboard, "Completed", "0", "#16A34A"
        )

        self.pending_label = self.create_stat_card(
            dashboard, "Pending", "0", "#EA580C"
        )

    def create_stat_card(self, parent, title, value, color):

        card = tk.Frame(
            parent,
            bg="white",
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

        card.pack(side="left", fill="x", expand=True, padx=6)

        tk.Label(
            card,
            text=title,
            bg="white",
            fg="#64748B",
            font=("Arial", 10)
        ).pack(pady=(12, 3))

        label = tk.Label(
            card,
            text=value,
            bg="white",
            fg=color,
            font=("Arial", 22, "bold")
        )

        label.pack(pady=(0, 12))

        return label

    # Task input form
    def create_task_form(self):

        form = tk.LabelFrame(
            self.root,
            text=" Add / Edit Task ",
            bg="white",
            fg="#334155",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=12
        )

        form.pack(fill="x", padx=25, pady=8)

        tk.Label(
            form,
            text="Task Name",
            bg="white"
        ).grid(row=0, column=0, sticky="w")

        self.title_entry = ttk.Entry(
            form,
            width=35
        )

        self.title_entry.grid(
            row=1, column=0, padx=(0, 15), pady=5
        )

        tk.Label(
            form,
            text="Priority",
            bg="white"
        ).grid(row=0, column=1, sticky="w")

        self.priority_combo = ttk.Combobox(
            form,
            values=["High", "Medium", "Low"],
            state="readonly",
            width=15
        )

        self.priority_combo.set("Medium")

        self.priority_combo.grid(
            row=1, column=1, padx=10, pady=5
        )

        tk.Label(
            form,
            text="Due Date (YYYY-MM-DD)",
            bg="white"
        ).grid(row=0, column=2, sticky="w")

        self.date_entry = ttk.Entry(
            form,
            width=20
        )

        self.date_entry.grid(
            row=1, column=2, padx=10, pady=5
        )

        self.add_button = tk.Button(
            form,
            text="Add Task",
            bg="#2563EB",
            fg="white",
            relief="flat",
            padx=15,
            command=self.add_task
        )

        self.add_button.grid(
            row=1, column=3, padx=10
        )

        self.clear_button = tk.Button(
            form,
            text="Clear",
            bg="#E2E8F0",
            fg="#334155",
            relief="flat",
            padx=15,
            command=self.clear_form
        )

        self.clear_button.grid(
            row=1, column=4, padx=5
        )

    # Search and filter section
    def create_search_filter(self):

        section = tk.Frame(
            self.root,
            bg="#F4F6FA"
        )

        section.pack(fill="x", padx=25, pady=10)

        tk.Label(
            section,
            text="Search:",
            bg="#F4F6FA"
        ).pack(side="left")

        self.search_entry = ttk.Entry(
            section,
            width=30
        )

        self.search_entry.pack(side="left", padx=8)

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.refresh_tasks()
        )

        tk.Label(
            section,
            text="Filter:",
            bg="#F4F6FA"
        ).pack(side="left", padx=(20, 5))

        self.filter_combo = ttk.Combobox(
            section,
            values=["All", "Pending", "Completed"],
            state="readonly",
            width=15
        )

        self.filter_combo.set("All")

        self.filter_combo.pack(side="left")

        self.filter_combo.bind(
            "<<ComboboxSelected>>",
            lambda event: self.refresh_tasks()
        )

    # Display tasks in a table
    def create_task_table(self):

        table_frame = tk.Frame(
            self.root,
            bg="white"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=5
        )

        columns = (
            "id",
            "title",
            "status",
            "priority",
            "due_date"
        )

        self.task_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        headings = {
            "id": "ID",
            "title": "Task Name",
            "status": "Status",
            "priority": "Priority",
            "due_date": "Due Date"
        }

        widths = {
            "id": 60,
            "title": 350,
            "status": 120,
            "priority": 120,
            "due_date": 160
        }

        for column in columns:

            self.task_table.heading(
                column,
                text=headings[column]
            )

            self.task_table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.task_table.yview
        )

        self.task_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.task_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.task_table.bind(
            "<<TreeviewSelect>>",
            self.select_task
        )

        self.task_table.tag_configure(
            "completed",
            foreground="#16A34A"
        )

        self.task_table.tag_configure(
            "pending",
            foreground="#334155"
        )

        self.task_table.tag_configure(
            "overdue",
            foreground="#DC2626"
        )

    # Action buttons
    def create_action_buttons(self):

        actions = tk.Frame(
            self.root,
            bg="#F4F6FA"
        )

        actions.pack(fill="x", padx=25, pady=15)

        buttons = [
            ("Edit Task", "#2563EB", self.edit_task),
            ("Complete / Undo", "#16A34A", self.toggle_completed),
            ("Delete Task", "#DC2626", self.delete_task)
        ]

        for text, color, command in buttons:

            tk.Button(
                actions,
                text=text,
                bg=color,
                fg="white",
                relief="flat",
                padx=18,
                pady=8,
                command=command
            ).pack(side="left", padx=6)

    # Add new task
    def add_task(self):

        title = self.title_entry.get()
        priority = self.priority_combo.get()
        due_date = self.date_entry.get().strip()

        try:

            self.manager.add_task(
                title,
                priority,
                due_date
            )

            messagebox.showinfo(
                "Success",
                "Task added successfully!"
            )

            self.clear_form()
            self.refresh_tasks()

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

    # Clear input fields
    def clear_form(self):

        self.title_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)

        self.priority_combo.set("Medium")

        self.selected_task_id = None

        self.add_button.config(
            text="Add Task",
            command=self.add_task
        )

        for selected in self.task_table.selection():
            self.task_table.selection_remove(selected)

    # Refresh task table and statistics
    def refresh_tasks(self):

        for item in self.task_table.get_children():
            self.task_table.delete(item)

        search_text = self.search_entry.get().strip()
        filter_status = self.filter_combo.get()

        if search_text:
            tasks = self.manager.search_tasks(search_text)
        else:
            tasks = self.manager.filter_tasks(filter_status)

        if search_text and filter_status != "All":
            tasks = [
                task for task in tasks
                if (
                    task["completed"] ==
                    (filter_status == "Completed")
                )
            ]

        today = datetime.today().date()

        for task in tasks:

            if task["completed"]:
                status = "Completed"
                tag = "completed"

            elif task["due_date"]:
                due = datetime.strptime(
                    task["due_date"], "%Y-%m-%d"
                ).date()

                if due < today:
                    status = "Overdue"
                    tag = "overdue"
                else:
                    status = "Pending"
                    tag = "pending"

            else:
                status = "Pending"
                tag = "pending"

            self.task_table.insert(
                "",
                tk.END,
                values=(
                    task["id"],
                    task["title"],
                    status,
                    task["priority"],
                    task["due_date"] or "Not Set"
                ),
                tags=(tag,)
            )

        self.update_dashboard()

    # Update dashboard statistics
    def update_dashboard(self):

        summary = self.manager.get_summary()

        self.total_label.config(
            text=summary["total"]
        )

        self.completed_label.config(
            text=summary["completed"]
        )

        self.pending_label.config(
            text=summary["pending"]
        )

    # Get selected task
    def get_selected_task(self):

        selected = self.task_table.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Please select a task first."
            )
            return None

        values = self.task_table.item(
            selected[0], "values"
        )

        return self.manager.find_task(int(values[0]))

    # Select task and fill form
    def select_task(self, event):

        task = self.get_selected_task_silently()

        if task is None:
            return

        self.selected_task_id = task["id"]

        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, task["title"])

        self.priority_combo.set(task["priority"])

        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, task["due_date"])

        self.add_button.config(
            text="Update Task",
            command=self.edit_task
        )

    def get_selected_task_silently(self):

        selected = self.task_table.selection()

        if not selected:
            return None

        values = self.task_table.item(
            selected[0], "values"
        )

        return self.manager.find_task(int(values[0]))

    # Edit task
    def edit_task(self):

        task = self.get_selected_task()

        if task is None:
            return

        try:

            success = self.manager.edit_task(
                task["id"],
                self.title_entry.get(),
                self.priority_combo.get(),
                self.date_entry.get().strip()
            )

            if success:

                messagebox.showinfo(
                    "Success",
                    "Task updated successfully!"
                )

                self.clear_form()
                self.refresh_tasks()

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

    # Complete or undo task
    def toggle_completed(self):

        task = self.get_selected_task()

        if task is None:
            return

        self.manager.toggle_completed(task["id"])

        self.clear_form()
        self.refresh_tasks()

    # Delete task
    def delete_task(self):

        task = self.get_selected_task()

        if task is None:
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Delete '{task['title']}'?"
        )

        if confirm:

            self.manager.delete_task(task["id"])

            self.clear_form()
            self.refresh_tasks()

            messagebox.showinfo(
                "Success",
                "Task deleted successfully!"
            )
