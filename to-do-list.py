
# To-Do List Application - Version 3.0

import json
from datetime import datetime

tasks = []


# save all tasks in json file
def save_tasks():
    try:
        with open("tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)
    except OSError:
        print("Unable to save tasks.")


# load tasks from json file
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            saved_tasks = json.load(file)

            if not isinstance(saved_tasks, list):
                return []

            for task in saved_tasks:
                task.setdefault("priority", "Medium")
                task.setdefault("due_date", "")

            return saved_tasks

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Tasks file contains invalid data.")
        return []


# get task id from user
def get_task_id():
    try:
        task_id = int(input("Enter Task ID: "))
        return task_id
    except ValueError:
        print("Please enter a valid number.")
        return None


# find a task using its id
def find_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return None


# select task priority
def get_priority():
    while True:
        print("\nSelect Priority:")
        print("1. High")
        print("2. Medium")
        print("3. Low")

        choice = input("Enter your choice: ")

        if choice == "1":
            return "High"
        elif choice == "2":
            return "Medium"
        elif choice == "3":
            return "Low"
        else:
            print("Invalid priority. Try again.")


# get due date from user
def get_due_date():
    while True:
        due_date = input(
            "Enter due date (YYYY-MM-DD) or press Enter to skip: "
        ).strip()

        if not due_date:
            return ""

        try:
            datetime.strptime(due_date, "%Y-%m-%d")
            return due_date

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD format.")


# add a task to the list
def add_task():
    "Add a task to the list"

    task_title = input("Enter the task: ").strip()

    if not task_title:
        print("Task cannot be empty.")
        return

    task_id = 1

    for item in tasks:
        if item["id"] >= task_id:
            task_id = item["id"] + 1

    priority = get_priority()
    due_date = get_due_date()

    new_task = {
        "id": task_id,
        "title": task_title,
        "completed": False,
        "priority": priority,
        "due_date": due_date
    }

    tasks.append(new_task)
    save_tasks()

    print(f"<{task_title}> has been added to the list.")


# view all tasks
def view_tasks():
    "View all the tasks"

    if not tasks:
        print("No tasks in the list.")
    else:
        print("\n==== TO-DO LIST ====")

        for task in tasks:

            if task["completed"]:
                status = "Completed"
            else:
                status = "Pending"

            due_date = task["due_date"]

            if not due_date:
                due_date = "Not Set"

            print(f'\nID: {task["id"]}')
            print(f'Task: {task["title"]}')
            print(f'Status: {status}')
            print(f'Priority: {task["priority"]}')
            print(f'Due Date: {due_date}')
            print("------------------------")


# mark a task as completed
def mark_completed():
    "Mark a task as completed"

    pending_found = False

    print("\n==== PENDING TASKS ====")

    for task in tasks:
        if not task["completed"]:
            print(f'{task["id"]}. {task["title"]}')
            pending_found = True

    if not pending_found:
        print("No pending tasks available.")
        return

    task_id = get_task_id()

    if task_id is None:
        return

    task = find_task(task_id)

    if task is None:
        print("Task ID not found.")
    elif task["completed"]:
        print("Task is already completed.")
    else:
        task["completed"] = True
        save_tasks()
        print(f'<{task["title"]}> has been completed.')


# delete a task from the list
def delete_task():
    "Delete a task from the list"

    if not tasks:
        print("No tasks available.")
        return

    view_tasks()

    task_id = get_task_id()

    if task_id is None:
        return

    task = find_task(task_id)

    if task is None:
        print("Task ID not found.")
        return

    confirm = input(
        f'Are you sure you want to delete "{task["title"]}"? (y/n): '
    ).lower()

    if confirm == "y":
        tasks.remove(task)
        save_tasks()
        print("Task deleted successfully.")
    else:
        print("Delete operation cancelled.")


# edit an existing task
def edit_task():
    "Edit a task from the list"

    if not tasks:
        print("No tasks available.")
        return

    view_tasks()

    task_id = get_task_id()

    if task_id is None:
        return

    task = find_task(task_id)

    if task is None:
        print("Task ID not found.")
        return

    print("\n==== EDIT TASK ====")
    print("1. Edit Task Name")
    print("2. Change Priority")
    print("3. Change Due Date")

    choice = input("Enter your choice: ")

    if choice == "1":
        new_title = input("Enter new task name: ").strip()

        if new_title:
            task["title"] = new_title
            save_tasks()
            print("Task name updated successfully.")
        else:
            print("Task name cannot be empty.")

    elif choice == "2":
        task["priority"] = get_priority()
        save_tasks()
        print("Priority updated successfully.")

    elif choice == "3":
        task["due_date"] = get_due_date()
        save_tasks()
        print("Due date updated successfully.")

    else:
        print("Invalid choice.")


# search for a task
def search_task():
    "Search a task by name"

    search = input("Enter task name to search: ").strip().lower()

    if not search:
        print("Please enter a search term.")
        return

    found = False

    for task in tasks:
        if search in task["title"].lower():

            status = "Completed" if task["completed"] else "Pending"

            print(f'\nID: {task["id"]}')
            print(f'Task: {task["title"]}')
            print(f'Status: {status}')
            print(f'Priority: {task["priority"]}')

            found = True

    if not found:
        print("No matching task found.")


# filter tasks by status
def filter_tasks():
    "Filter pending and completed tasks"

    print("\n==== FILTER TASKS ====")
    print("1. Pending Tasks")
    print("2. Completed Tasks")

    choice = input("Enter your choice: ")

    if choice == "1":
        status = False
    elif choice == "2":
        status = True
    else:
        print("Invalid choice.")
        return

    found = False

    for task in tasks:
        if task["completed"] == status:
            print(f'{task["id"]}. {task["title"]}')
            found = True

    if not found:
        print("No matching tasks found.")


# show task summary
def task_summary():
    "Display task statistics"

    total_tasks = len(tasks)
    completed_count = 0
    pending_count = 0

    for task in tasks:
        if task["completed"]:
            completed_count += 1
        else:
            pending_count += 1

    print("\n==== TASK SUMMARY ====")
    print(f"Total Tasks: {total_tasks}")
    print(f"Completed Tasks: {completed_count}")
    print(f"Pending Tasks: {pending_count}")


# main function
def main():
    global tasks

    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST APPLICATION =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Edit Task")
        print("6. Search Task")
        print("7. Filter Tasks")
        print("8. Task Summary")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            mark_completed()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            edit_task()

        elif choice == "6":
            search_task()

        elif choice == "7":
            filter_tasks()

        elif choice == "8":
            task_summary()

        elif choice == "9":
            print("Thank you for using To-Do List Application!")
            break

        else:
            print("Invalid choice. Please try again.")


# run the application
if __name__ == "__main__":
    main()
