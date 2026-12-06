import unittest
from datetime import date

from planner import Task, make_plan


class PlannerTests(unittest.TestCase):
    def test_priority_and_partial_allocation_on_deadline(self):
        day = date(2026, 12, 7)
        reading = Task("Чтение", day, 3, 1)
        review = Task("Повторение", day, 2, 3)

        plan, overdue, unplaced = make_plan([reading, review], day, 3)

        self.assertEqual(plan, {day: [(review, 2), (reading, 1)]})
        self.assertEqual(overdue, [])
        self.assertEqual(unplaced, [(reading, 2)])

    def test_long_task_is_split_across_days(self):
        start = date(2026, 12, 7)
        deadline = date(2026, 12, 8)
        task = Task("Пробный вариант", deadline, 5, 2)

        plan, overdue, unplaced = make_plan([task], start, 3)

        self.assertEqual(plan, {start: [(task, 3)], deadline: [(task, 2)]})
        self.assertEqual(overdue, [])
        self.assertEqual(unplaced, [])

    def test_overdue_task_is_reported_separately(self):
        start = date(2026, 12, 7)
        task = Task("Конспект", date(2026, 12, 6), 1, 2)

        plan, overdue, unplaced = make_plan([task], start, 3)

        self.assertEqual(plan, {})
        self.assertEqual(overdue, [task])
        self.assertEqual(unplaced, [])

    def test_zero_daily_limit_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Дневной лимит"):
            make_plan([], date(2026, 12, 7), 0)
