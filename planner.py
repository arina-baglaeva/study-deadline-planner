import argparse
import csv
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path


@dataclass(frozen=True)
class Task:
    name: str
    deadline: date
    hours: int
    priority: int


def read_tasks(path: Path) -> list[Task]:
    required = {"task", "deadline", "hours", "priority"}
    tasks = []

    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, strict=True)
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("В CSV нужны столбцы task, deadline, hours, priority.")

        for row in reader:
            try:
                name = (row["task"] or "").strip()
                deadline = date.fromisoformat(row["deadline"])
                hours = int(row["hours"])
                priority = int(row["priority"])
                if None in row or not name or hours < 1 or not 1 <= priority <= 3:
                    raise ValueError
            except (TypeError, ValueError):
                raise ValueError(
                    f"Строка {reader.line_num}: проверьте название, дату, "
                    "целое число часов больше нуля и приоритет от 1 до 3."
                ) from None
            tasks.append(Task(name, deadline, hours, priority))

    if not tasks:
        raise ValueError("В CSV нет задач.")
    return tasks


def make_plan(tasks: list[Task], start: date, daily_hours: int):
    if daily_hours < 1:
        raise ValueError("Дневной лимит должен быть больше нуля.")

    plan = defaultdict(list)
    used_hours = defaultdict(int)
    overdue = []
    unplaced = []

    ordered_tasks = sorted(tasks, key=lambda task: (task.deadline, -task.priority))
    for task in ordered_tasks:
        if task.deadline < start:
            overdue.append(task)
            continue

        remaining = task.hours
        days_until_deadline = (task.deadline - start).days
        for offset in range(days_until_deadline + 1):
            day = start + timedelta(days=offset)
            hours = min(remaining, daily_hours - used_hours[day])
            if hours:
                plan[day].append((task, hours))
                used_hours[day] += hours
                remaining -= hours
            if remaining == 0:
                break

        if remaining:
            unplaced.append((task, remaining))

    return dict(plan), overdue, unplaced


def render_report(plan, overdue, unplaced, start: date, daily_hours: int) -> str:
    lines = [
        "# Учебный план",
        "",
        f"Дата начала: {start.isoformat()}",
        f"Дневной лимит: {daily_hours} ч",
        "",
        "## План по дням",
    ]
    for day, entries in sorted(plan.items()):
        total = sum(hours for _, hours in entries)
        lines.extend(["", f"### {day.isoformat()} — {total} ч"])
        for task, hours in entries:
            lines.append(f"- {task.name} — {hours} ч (срок {task.deadline})")
    if not plan:
        lines.append("- Нет запланированных часов.")

    lines.extend(["", "## Просроченные задачи"])
    lines.extend(f"- {task.name} — срок {task.deadline}" for task in overdue)
    if not overdue:
        lines.append("- Нет просроченных задач.")

    lines.extend(["", "## Часы, которые не поместились до срока"])
    for task, hours in unplaced:
        lines.append(f"- {task.name} — {hours} ч (срок {task.deadline})")
    if not unplaced:
        lines.append("- Все часы по задачам с действующими сроками распределены.")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Составить учебный план из CSV.")
    parser.add_argument("--input", type=Path, required=True, help="Путь к CSV")
    parser.add_argument("--start", type=date.fromisoformat, required=True)
    parser.add_argument("--daily-hours", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True, help="Путь к отчёту")
    args = parser.parse_args()

    try:
        tasks = read_tasks(args.input)
        plan, overdue, unplaced = make_plan(tasks, args.start, args.daily_hours)
        report = render_report(plan, overdue, unplaced, args.start, args.daily_hours)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report, encoding="utf-8")
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.exit(1, f"Ошибка: {error}\n")

    print(f"Готов отчёт: {args.output}. Обработано задач: {len(tasks)}.")


if __name__ == "__main__":
    main()
