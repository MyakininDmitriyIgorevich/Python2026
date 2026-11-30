"""Автоматические тесты бизнес-логики (запуск: python -m unittest -v)."""

import unittest

from logic import (
    add_record,
    delete_record,
    find_records,
    set_completed,
    statistics,
    validate_records,
)


class ValidateRecordsTests(unittest.TestCase):
    def test_empty_list_is_valid(self):
        self.assertIsNone(validate_records([]))

    def test_valid_records_and_extra_fields_are_allowed(self):
        records = [{
            "id": 1,
            "title": "Задача",
            "category": "Алгоритмы",
            "amount": 3,
            "completed": False,
            "comment": "Дополнительное поле",
        }]
        self.assertIsNone(validate_records(records))
        self.assertEqual(records[0]["comment"], "Дополнительное поле")

    def test_duplicate_ids_are_rejected(self):
        records = [
            {"id": 1, "title": "A", "category": "X", "amount": 1, "completed": False},
            {"id": 1, "title": "B", "category": "Y", "amount": 2, "completed": True},
        ]
        with self.assertRaisesRegex(ValueError, "повторяющийся ID"):
            validate_records(records)

    def test_bool_is_not_accepted_as_id_or_amount(self):
        for field, value in (("id", True), ("amount", False)):
            record = {"id": 1, "title": "A", "category": "X", "amount": 1, "completed": False}
            record[field] = value
            with self.subTest(field=field):
                with self.assertRaises(ValueError):
                    validate_records([record])

    def test_all_required_types_are_strict(self):
        base = {"id": 1, "title": "A", "category": "X", "amount": 1, "completed": False}
        invalid_cases = [
            ("title", "   "),
            ("category", "  "),
            ("amount", -1),
            ("completed", 1),
            ("id", 0),
        ]
        for field, value in invalid_cases:
            record = dict(base)
            record[field] = value
            with self.subTest(field=field, value=value):
                with self.assertRaises(ValueError):
                    validate_records([record])


class RecordOperationsTests(unittest.TestCase):
    def setUp(self):
        self.records = [
            {"id": 1, "title": "Сортировка слиянием", "category": "Алгоритмы", "amount": 15, "completed": True},
            {"id": 2, "title": "Калькулятор", "category": "Алгоритмы", "amount": 10, "completed": False},
            {"id": 3, "title": "REST API", "category": "Веб-разработка", "amount": 20, "completed": False},
        ]

    def test_add_strips_fields_and_uses_max_id_plus_one(self):
        del self.records[0]
        added = add_record(self.records, "  Новая задача  ", "  Тестирование ", 0)
        self.assertEqual(added["id"], 4)
        self.assertEqual(added["title"], "Новая задача")
        self.assertEqual(added["category"], "Тестирование")
        self.assertFalse(added["completed"])

    def test_repeated_titles_are_allowed_with_different_ids(self):
        added = add_record(self.records, "Калькулятор", "Практика", 2)
        self.assertEqual(added["title"], self.records[1]["title"])
        self.assertNotEqual(added["id"], self.records[1]["id"])

    def test_find_is_case_insensitive_and_does_not_change_list(self):
        original = [dict(record) for record in self.records]
        found = find_records(self.records, "rest")
        self.assertEqual([record["id"] for record in found], [3])
        self.assertEqual(self.records, original)

    def test_find_rejects_empty_query(self):
        with self.assertRaises(ValueError):
            find_records(self.records, "   ")

    def test_set_status_returns_false_for_unknown_id(self):
        before = [dict(record) for record in self.records]
        self.assertFalse(set_completed(self.records, 99, True))
        self.assertEqual(self.records, before)

    def test_set_status_explicitly_sets_false(self):
        self.assertTrue(set_completed(self.records, 1, False))
        self.assertFalse(self.records[0]["completed"])

    def test_delete_preserves_remaining_ids_and_next_id(self):
        self.assertTrue(delete_record(self.records, 1))
        self.assertEqual([item["id"] for item in self.records], [2, 3])
        added = add_record(self.records, "Ещё одна", "Практика", 1)
        self.assertEqual(added["id"], 4)
        self.assertFalse(delete_record(self.records, 100))

    def test_statistics_for_empty_list(self):
        self.assertEqual(statistics([]), {
            "total": 0,
            "completed": 0,
            "not_completed": 0,
            "amount_total": 0,
            "amount_by_category": {},
        })

    def test_statistics_totals_and_sorted_categories(self):
        original = [dict(record) for record in self.records]
        result = statistics(self.records)
        self.assertEqual(result["total"], 3)
        self.assertEqual(result["completed"], 1)
        self.assertEqual(result["not_completed"], 2)
        self.assertEqual(result["amount_total"], 45)
        self.assertEqual(result["amount_by_category"], {
            "Алгоритмы": 25,
            "Веб-разработка": 20,
        })
        self.assertEqual(self.records, original)

    def test_categories_are_grouped_after_stripping(self):
        records = [
            {"id": 1, "title": "A", "category": "Алгоритмы", "amount": 2, "completed": False},
            {"id": 2, "title": "B", "category": " Алгоритмы ", "amount": 3, "completed": True},
        ]
        self.assertEqual(statistics(records)["amount_by_category"], {"Алгоритмы": 5})


if __name__ == "__main__":
    unittest.main()
