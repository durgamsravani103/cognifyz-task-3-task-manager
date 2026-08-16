class Task:
    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.status = "Pending"


tasks = []


def pause():
    input("\nPress Enter to continue...")


def create_task():
    print("\n" + "=" * 50)
    print("                  CREATE TASK")
    print("=" * 50)

    title = input("Enter task title: ").strip()

    if title == "":
        print("Task title cannot be empty.")
        pause()
        return

    description = input("Enter task description: ").strip()

    if description == "":
        print("Task description cannot be empty.")
        pause()
        return

    task_id = len(tasks) + 1

    task = Task(task_id, title, description)
    tasks.append(task)

    print("\nTask created successfully!")
    print("Task ID:", task_id)

    pause()


def view_tasks():
    print("\n" + "=" * 50)
    print("                  ALL TASKS")
    print("=" * 50)

    if len(tasks) == 0:
        print("No tasks available.")
        pause()
        return

    for task in tasks:
        print("\nTask ID    :", task.task_id)
        print("Title      :", task.title)
        print("Description:", task.description)
        print("Status     :", task.status)
        print("-" * 50)

    pause()


def find_task(task_id):
    for task in tasks:
        if task.task_id == task_id:
            return task

    return None


def update_task():
    print("\n" + "=" * 50)
    print("                  UPDATE TASK")
    print("=" * 50)

    if len(tasks) == 0:
        print("No tasks available.")
        pause()
        return

    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        pause()
        return

    task = find_task(task_id)

    if task is None:
        print("Task not found.")
        pause()
        return

    print("\nCurrent title:", task.title)
    new_title = input("Enter new title (press Enter to keep current): ").strip()

    print("Current description:", task.description)
    new_description = input(
        "Enter new description (press Enter to keep current): "
    ).strip()

    print("\nCurrent status:", task.status)
    print("1. Pending")
    print("2. Completed")

    status_choice = input(
        "Choose status (1/2, press Enter to keep current): "
    ).strip()

    if new_title != "":
        task.title = new_title

    if new_description != "":
        task.description = new_description

    if status_choice == "1":
        task.status = "Pending"
    elif status_choice == "2":
        task.status = "Completed"
    elif status_choice != "":
        print("Invalid status. Existing status kept.")

    print("\nTask updated successfully!")

    pause()


def delete_task():
    print("\n" + "=" * 50)
    print("                  DELETE TASK")
    print("=" * 50)

    if len(tasks) == 0:
        print("No tasks available.")
        pause()
        return

    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        pause()
        return

    task = find_task(task_id)

    if task is None:
        print("Task not found.")
        pause()
        return

    print("\nTask found:")
    print("Title:", task.title)

    confirmation = input("Delete this task? (Y/N): ").strip().upper()

    if confirmation == "Y":
        tasks.remove(task)
        print("\nTask deleted successfully!")

    elif confirmation == "N":
        print("\nDelete cancelled.")

    else:
        print("\nInvalid choice. Delete cancelled.")

    pause()


def display_menu():
    print("\n" + "=" * 50)
    print("                  TASK MANAGER")
    print("=" * 50)
    print("1. Create Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    print("=" * 50)


def main():
    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            create_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            update_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            print("\nThank you for using Task Manager!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice.")
            print("Please enter a number from 1 to 5.")
            pause()


if __name__ == "__main__":
    main()