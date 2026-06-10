import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import List

from rich.console import Console
from rich.table import Table

TASK_FILE = Path("tasks.json")
console = Console()


@dataclass
class Task:
    id: int
    title: str
    completed: bool = False

    def to_dict(self) -> dict:
        return asdict(self)


class TaskManager:
    def __init__(self, storage_file: Path = TASK_FILE):
        self.storage_file = storage_file
        self.tasks: List[Task] = self._load_tasks()

    def _load_tasks(self) -> List[Task]:
        if self.storage_file.exists():
            with self.storage_file.open("r", encoding="utf-8") as file:
                try:
                    data = json.load(file)
                except json.JSONDecodeError:
                    return []
                return [Task(**item) for item in data]
        return []

    def save(self) -> Path:
        with self.storage_file.open("w", encoding="utf-8") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=2)
        return self.storage_file

    def add_task(self, title: str) -> Task:
        new_id = 1 if not self.tasks else max(task.id for task in self.tasks) + 1
        task = Task(id=new_id, title=title)
        self.tasks.append(task)
        self.save()
        console.print(f"[green]Task added:[/] {task.title} (id={task.id})")
        return task

    def complete_task(self, task_id: int) -> Task:
        for task in self.tasks:
            if task.id == task_id:
                if task.completed:
                    console.print(f"[yellow]Task {task.id} is already complete.[/]")
                else:
                    task.completed = True
                    self.save()
                    console.print(f"[green]Task completed:[/] {task.title} (id={task.id})")
                return task
        raise ValueError(f"No task with id {task_id} found.")

    def list_tasks(self) -> List[Task]:
        table = Table(title="Task List", show_header=True, header_style="bold cyan")
        table.add_column("ID", justify="right")
        table.add_column("Task")
        table.add_column("Status")

        for task in self.tasks:
            status = "✅ Complete" if task.completed else "⏳ Pending"
            table.add_row(str(task.id), task.title, status)

        console.print(table)
        return self.tasks


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Task manager CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add-task", help="Add a new task")
    add_parser.add_argument("title", help="Title of the task")

    complete_parser = subparsers.add_parser("complete-task", help="Mark a task as complete")
    complete_parser.add_argument("task_id", type=int, help="ID of the task to complete")

    subparsers.add_parser("list-tasks", help="List all tasks")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    manager = TaskManager()

    if args.command == "add-task":
        manager.add_task(args.title)
    elif args.command == "complete-task":
        try:
            manager.complete_task(args.task_id)
        except ValueError as exc:
            console.print(f"[red]ERROR:[/] {exc}")
    elif args.command == "list-tasks":
        manager.list_tasks()


if __name__ == "__main__":
    main()
