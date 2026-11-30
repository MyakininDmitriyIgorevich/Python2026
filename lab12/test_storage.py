"""Автоматические тесты JSON-хранилища."""

import json
import tempfile
import unittest
from pathlib import Path

from storage import DataFileError, load_records, save_records


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.directory = Path(self.temp_dir.name)
        self.path = self.directory / "data.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_missing_file_returns_empty_list(self):
        self.assertEqual(load_records(self.path), [])

    def test_save_and_load_round_trip_utf8(self):
        records = [
            {"id": 1, "title": "Сложная задача", "category": "Алгоритмы", "amount": 12, "completed": True},
            {"id": 2, "title": "API", "category": "Веб-разработка", "amount": 0, "completed": False,
             "note": "Дополнительное поле сохраняется"},
        ]
        save_records(self.path, records)
        loaded = load_records(self.path)
        self.assertEqual(loaded, records)
        raw_text = self.path.read_text(encoding="utf-8")
        self.assertIn("Сложная задача", raw_text)
        self.assertNotIn("\\u", raw_text)

    def test_empty_json_list_is_valid(self):
        self.path.write_text("[]", encoding="utf-8")
        self.assertEqual(load_records(self.path), [])

    def test_broken_json_raises_and_file_is_not_overwritten(self):
        original = "[broken json"
        self.path.write_text(original, encoding="utf-8")
        with self.assertRaises(DataFileError):
            load_records(self.path)
        self.assertEqual(self.path.read_text(encoding="utf-8"), original)

    def test_wrong_encoding_raises(self):
        self.path.write_bytes(b"\xff\xfe\xfa")
        with self.assertRaisesRegex(DataFileError, "UTF-8"):
            load_records(self.path)

    def test_wrong_structure_and_duplicate_ids_raise(self):
        self.path.write_text(json.dumps({"id": 1}), encoding="utf-8")
        with self.assertRaisesRegex(DataFileError, "корень JSON"):
            load_records(self.path)

        duplicated = [
            {"id": 1, "title": "A", "category": "X", "amount": 1, "completed": False},
            {"id": 1, "title": "B", "category": "Y", "amount": 2, "completed": True},
        ]
        self.path.write_text(json.dumps(duplicated), encoding="utf-8")
        with self.assertRaisesRegex(DataFileError, "повторяющийся ID"):
            load_records(self.path)

    def test_save_validates_before_writing(self):
        self.path.write_text("previous contents", encoding="utf-8")
        invalid_records = [{"id": 1, "title": "A", "category": "X", "amount": -1, "completed": False}]
        with self.assertRaises(ValueError):
            save_records(self.path, invalid_records)
        self.assertEqual(self.path.read_text(encoding="utf-8"), "previous contents")


if __name__ == "__main__":
    unittest.main()
