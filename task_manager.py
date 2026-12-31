
from datetime import datetime
from storage import save_tasks, load_tasks


class TaskManager:

    def __init__(self):
        self.tasks = load_tasks()

    def generate_task_id(self):
        if not self.tasks:
            return 1

        return max(task["id"] for task in self.tasks) + 1

    def add_task(self, title, priority, due_date):
        title = title.strip()

        if not title:
            raise ValueError("Task title cannot be empty.")

        if priority not in ["High", "Medium", "Low"]:
            raise ValueError("Invalid priority.")

        if due_date:
            datetime.strptime(due_date, "%Y-%m-%d")

        task = {
            "id": self.generate_task_id(),
            "title": title,
            "completed": False,
            "priority": priority,
            "due_date": due_date
        }

        self.tasks.append(task)
        save_tasks(self.tasks)

        return task

    def get_all_tasks(self):
        return self.tasks

    def find_task(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                return task

        return None

    def edit_task(self, task_id, title, priority, due_date):
        task = self.find_task(task_id)

        if task is None:
            return False

        title = title.strip()

        if not title:
            raise ValueError("Task title cannot be empty.")

        if priority not in ["High", "Medium", "Low"]:
            raise ValueError("Invalid priority.")

        if due_date:
            datetime.strptime(due_date, "%Y-%m-%d")

        task["title"] = title
        task["priority"] = priority
        task["due_date"] = due_date

        save_tasks(self.tasks)
        return True

    def delete_task(self, task_id):
        task = self.find_task(task_id)

        if task is None:
            return False

        self.tasks.remove(task)
        save_tasks(self.tasks)

        return True

    def toggle_completed(self, task_id):
        task = self.find_task(task_id)

        if task is None:
            return False

        task["completed"] = not task["completed"]
        save_tasks(self.tasks)

        return True

    def search_tasks(self, keyword):
        keyword = keyword.lower().strip()

        return [
            task for task in self.tasks
            if keyword in task["title"].lower()
        ]

    def filter_tasks(self, status):
        if status == "All":
            return self.tasks

        completed = status == "Completed"

        return [
            task for task in self.tasks
            if task["completed"] == completed
        ]

    def get_summary(self):
        total = len(self.tasks)

        completed = sum(
            1 for task in self.tasks if task["completed"]
        )

        pending = total - completed

        return {
            "total": total,
            "completed": completed,
            "pending": pending
        }

