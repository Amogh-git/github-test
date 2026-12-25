"""A tiny JSON-backed command-line task list."""

import argparse
import json
from pathlib import Path


TASKS_FILE = Path("tasks.json")


def load_tasks():
    if not TASKS_FILE.exists():
        return []
    try:
        return json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        raise SystemExit(f"{TASKS_FILE} is not valid JSON; fix or remove it first.")


def save_tasks(tasks):
    TASKS_FILE.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Keep a tiny list of tasks.")
    commands = parser.add_subparsers(dest="command", required=True)

    add_parser = commands.add_parser("add", help="add a task")
    add_parser.add_argument("text", help="task description")
    add_parser.add_argument(
        "--priority",
        choices=("low", "normal", "high"),
        default="normal",
        help="task priority (default: normal)",
    )
    commands.add_parser("list", help="show tasks")

    done_parser = commands.add_parser("done", help="mark a task complete")
    done_parser.add_argument("id", type=int, help="task number shown by list")

    remove_parser = commands.add_parser("remove", help="remove a task")
    remove_parser.add_argument("id", type=int, help="task number shown by list")
    commands.add_parser("clear-done", help="remove all completed tasks")

    args = parser.parse_args()
    tasks = load_tasks()

    if args.command == "add":
        tasks.append({"text": args.text, "done": False, "priority": args.priority})
        save_tasks(tasks)
        print(f"Added task {len(tasks)}.")
    elif args.command == "list":
        if not tasks:
            print("No tasks yet. Add one with: python todo.py add \"your task\"")
        for number, task in enumerate(tasks, start=1):
            marker = "x" if task["done"] else " "
            priority = task.get("priority", "normal")
            print(f"{number}. [{marker}] [{priority}] {task['text']}")
    elif args.command in {"done", "remove"}:
        if not 1 <= args.id <= len(tasks):
            raise SystemExit(f"Task {args.id} does not exist.")
        task = tasks[args.id - 1]
        if args.command == "done":
            task["done"] = True
            save_tasks(tasks)
            print(f"Completed: {task['text']}")
        else:
            removed = tasks.pop(args.id - 1)
            save_tasks(tasks)
            print(f"Removed: {removed['text']}")
    elif args.command == "clear-done":
        remaining = [task for task in tasks if not task["done"]]
        removed_count = len(tasks) - len(remaining)
        save_tasks(remaining)
        print(f"Removed {removed_count} completed task(s).")


if __name__ == "__main__":
    main()
