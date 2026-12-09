import argparse
import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def add_task(title, priority):
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority.lower(),
        "done": False,
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{task['id']}: '{title}' [{task['priority'].upper()}]")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found. Add one with: python taskflow.py add \"Your task\"")
        return

    print("\nYour Tasks:")
    for task in tasks:
        status = "✔" if task["done"] else " "
        print(f"  [{status}] {task['id']}. {task['title']} ({task['priority'].upper()})")
    print()


def complete_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print(f"Marked task #{task_id} as completed.")
            return
    print(f"Task #{task_id} not found.")


def main():
    parser = argparse.ArgumentParser(description="TaskFlow CLI - Terminal Task Manager")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", type=str, help="Task description")
    add_parser.add_argument(
        "--priority",
        choices=["high", "medium", "low"],
        default="medium",
        help="Task priority level",
    )

    # List command
    subparsers.add_parser("list", help="List all tasks")

    # Done command
    done_parser = subparsers.add_parser("done", help="Mark a task as completed")
    done_parser.add_argument("id", type=int, help="ID of the task to complete")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.title, args.priority)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        complete_task(args.id)


if __name__ == "__main__":
    main()
