
import json
import os


DATA_DIR = "data"
FILE_PATH = os.path.join(DATA_DIR, "tasks.json")


def save_tasks(tasks):
    try:
        os.makedirs(DATA_DIR, exist_ok=True)

        with open(FILE_PATH, "w") as file:
            json.dump(tasks, file, indent=4)

    except OSError as error:
        print(f"Unable to save tasks: {error}")


def load_tasks():
    try:
        os.makedirs(DATA_DIR, exist_ok=True)

        if not os.path.exists(FILE_PATH):
            return []

        with open(FILE_PATH, "r") as file:
            saved_tasks = json.load(file)

        if not isinstance(saved_tasks, list):
            return []

        for task in saved_tasks:
            if isinstance(task, dict):
                task.setdefault("priority", "Medium")
                task.setdefault("due_date", "")
                task.setdefault("completed", False)

        return [
            task for task in saved_tasks
            if isinstance(task, dict)
            and all(key in task for key in ("id", "title"))
        ]

    except json.JSONDecodeError:
        print("Tasks file contains invalid JSON.")
        return []

    except OSError as error:
        print(f"Unable to load tasks: {error}")
        return []
