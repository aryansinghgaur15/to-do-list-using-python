
# To-Do List Application - Version 2.0

import json

tasks = []


# save all tasks in json file
def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)


# load tasks from json file
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


# get task id from user
def get_task_id():
    try:
        task_id = int(input("Enter Task ID: "))
        return task_id
    except ValueError:
        print("Please enter a valid number.")
        return None


# add a task to the list
def add_task():
    "Add a task to the list"

    task = input("Enter the task: ").strip()

    if not task:
        print("Task cannot be empty.")
        return

    task_id = 1

    for item in tasks:
        if item["id"] >= task_id:
            task_id = item["id"] + 1

    new_task = {
        "id": task_id,
        "title": task,
        "completed": False
    }

    tasks.append(new_task)
    save_tasks()

    print(f"<{task}> has been added to the list.")


# view all tasks
def view_tasks():
    "View all the tasks"

    if not tasks:
        print("No tasks in the list.")
    else:
        print("\n==== TO-DO LIST ====")

        for task in tasks:

            if task["completed"]:
                status = "Completed 👍"
            else:
                status = "Pending"

            print(f'{task["id"]}. {task["title"]} - {status}')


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

    for task in tasks:
        if task["id"] == task_id:

            if task["completed"]:
                print("Task is already completed.")
            else:
                task["completed"] = True
                save_tasks()
                print(f'<{task["title"]}> has been completed.')

            return

    print("Task ID not found.")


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

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks()
            print(f'<{task["title"]}> has been deleted.')
            return

    print("Task ID not found.")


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

    for task in tasks:
        if task["id"] == task_id:

            new_title = input("Enter the new task name: ").strip()

            if new_title:
                task["title"] = new_title
                save_tasks()
                print("Task updated successfully.")
            else:
                print("Task name cannot be empty.")

            return

    print("Task ID not found.")


# search for a task
def search_task():
    "Search a task by name"

    search = input("Enter task name to search: ").strip().lower()

    found = False

    for task in tasks:
        if search in task["title"].lower():
            print(f'{task["id"]}. {task["title"]}')
            found = True

    if not found:
        print("No matching task found.")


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
        print("7. Exit")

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
            print("Thank you for using To-Do List Application!")
            break

        else:
            print("Invalid choice. Please try again.")


# run the application
main()
