# To-Do List Application

tasks = []
completed_tasks = set()


# add a task to the list
def add_task():
    "Add a task to the list"
    task = input("Enter the task: ")
    tasks.append(task)
    print(f"<{task}> has been added to the list..")


# view all tasks
def view_tasks():
    "View all the tasks"
    if not tasks and not completed_tasks:
        print("No tasks in the list.")
    else:
        print("\n==== To-Do List ====")

        for idx, task in enumerate(tasks, start=1):
            status = "Pending"
            print(f"{idx}. {task} - {status}")

        for idx, task in enumerate(completed_tasks, start=len(tasks)+1):
            status = "Completed 👍"
            print(f"{idx}. {task} - {status}")


# mark a task as completed
# mark a task as completed
def mark_completed():
    "Mark a task as completed"

    if not tasks:
        print("No pending tasks available.")
    else:
        print("\n==== Select Task to Complete ====")

        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task}")

        choice = int(input("Enter task number to mark as completed: "))

        if 1 <= choice <= len(tasks):
            task = tasks.pop(choice - 1)
            completed_tasks.add(task)
            print(f"<{task}> has been marked as completed.")
        else:
            print("Invalid task number.")


# delete a task from the list
def delete_task():
    "Delete a task from the list"
    task = input("Enter the task to delete: ")

    if task in tasks:
        tasks.remove(task)
        print(f"<{task}> has been deleted.")
    elif task in completed_tasks:
        completed_tasks.remove(task)
        print(f"<{task}> has been deleted.")
    else:
        print("Task not found in the list.")


# main function
def main():
    while True:
        print("\n==== TO-DO LIST APPLICATION ====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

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
            print("Thank you for using To-Do List Application!")
            break

        else:
            print("Invalid choice. Please try again.")


# run the application
main()