
import json
import unittest
from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "cases.json"
)

class TestDataset(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with open(DATA_FILE, encoding="utf-8") as f:
            cls.cases = json.load(f)

    def test_minimum_cases(self):
        self.assertGreaterEqual(len(self.cases), 3)

    def test_required_fields(self):
        for case in self.cases:
            for field in ("id", "error_type", "buggy_code"):
                self.assertTrue(case.get(field))

    def test_unique_ids(self):
        ids = [case["id"] for case in self.cases]
        self.assertEqual(len(ids), len(set(ids)))

if __name__ == "__main__":
    unittest.main()
