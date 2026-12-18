import unittest, json
from pathlib import Path
from main import run


class Checks(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("sample.json").read_text(encoding="utf8"))

    def test_demo(self):
        result = run(self.data)
        self.assertTrue(result)
        json.dumps(result, allow_nan=False)

    def test_reorder(self):
        a = self.data["old"]
        self.assertFalse(run(dict(old=a, new=a[::-1]))["changed"])

    def test_change(self):
        self.assertTrue(run(self.data)["changed"][0]["numbers_changed"])
