import json
import unittest
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "techradarinfo.json"

REQUIRED_FIELDS = {"name", "ring", "quadrant", "isNew", "description"}
VALID_RINGS = {"Adopt", "Trial", "Assess", "Caution"}
VALID_QUADRANTS = {"Techniques", "Tools", "Platforms", "languages-and-frameworks"}


def load_data():
    with DATA_PATH.open(encoding="utf-8") as f:
        return json.load(f)


class TestTechRadarData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_data()

    def test_file_is_valid_json_array(self):
        self.assertIsInstance(self.data, list)
        self.assertGreater(len(self.data), 0)

    def test_entries_are_objects(self):
        for i, entry in enumerate(self.data):
            with self.subTest(index=i):
                self.assertIsInstance(entry, dict)

    def test_required_fields_present(self):
        for entry in self.data:
            with self.subTest(name=entry.get("name")):
                missing = REQUIRED_FIELDS - entry.keys()
                self.assertFalse(missing, f"missing fields: {missing}")

    def test_no_unexpected_fields(self):
        for entry in self.data:
            with self.subTest(name=entry.get("name")):
                extra = entry.keys() - REQUIRED_FIELDS
                self.assertFalse(extra, f"unexpected fields: {extra}")

    def test_name_is_nonempty_string(self):
        for entry in self.data:
            with self.subTest(name=entry.get("name")):
                self.assertIsInstance(entry["name"], str)
                self.assertTrue(entry["name"].strip())

    def test_names_are_unique(self):
        names = [entry["name"] for entry in self.data]
        duplicates = {n for n in names if names.count(n) > 1}
        self.assertFalse(duplicates, f"duplicate names: {duplicates}")

    def test_ring_is_valid(self):
        for entry in self.data:
            with self.subTest(name=entry.get("name")):
                self.assertIn(entry["ring"], VALID_RINGS)

    def test_quadrant_is_valid(self):
        for entry in self.data:
            with self.subTest(name=entry.get("name")):
                self.assertIn(entry["quadrant"], VALID_QUADRANTS)

    def test_isnew_is_boolean(self):
        for entry in self.data:
            with self.subTest(name=entry.get("name")):
                self.assertIsInstance(entry["isNew"], bool)

    def test_description_is_nonempty_string(self):
        for entry in self.data:
            with self.subTest(name=entry.get("name")):
                self.assertIsInstance(entry["description"], str)
                self.assertTrue(entry["description"].strip())

    def test_every_quadrant_and_ring_used(self):
        rings = {entry["ring"] for entry in self.data}
        quadrants = {entry["quadrant"] for entry in self.data}
        self.assertEqual(rings, VALID_RINGS)
        self.assertEqual(quadrants, VALID_QUADRANTS)


if __name__ == "__main__":
    unittest.main()
