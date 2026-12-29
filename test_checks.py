import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from keyecho import check


class Tests(unittest.TestCase):

    def test_nested(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('{"items":[{"id":1,"id":2}]}', encoding="utf8")
            self.assertEqual(len(list(check(path))), 1)

    def test_separate_objects(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('[{"a":1},{"a":2}]', encoding="utf8")
            self.assertEqual(len(list(check(path))), 0)

    def test_repeated(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('{"":0,"":1,"":2}', encoding="utf8")
            self.assertEqual(len(list(check(path))), 2)

    def test_escaped_path(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('{"a/b~":{"id":1,"id":2}}', encoding="utf8")
            findings = list(check(path))
            self.assertEqual(len(findings), 1)
            self.assertIn("/a~1b~0/id", findings[0])
