import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from analyse import first_window, read_runs


class TestWindow(unittest.TestCase):
    def test_bundled_examples(self):
        runs = read_runs()
        self.assertEqual(first_window(runs["steady"]), 10)
        self.assertEqual(first_window(runs["interrupted"]), 16)

    def test_inclusive_boundaries(self):
        self.assertEqual(first_window([(0, 3.5), (2, 4.0), (4, 4.5)]), 4)

    def test_empty_or_short_sequence(self):
        self.assertIsNone(first_window([]))
        self.assertIsNone(first_window([(0, 4), (2, 4)]))

    def test_missing_intervals_reset_the_count(self):
        self.assertIsNone(first_window([(0, 4), (2, 4), (6, 4)]))
        self.assertEqual(first_window([(0, 4), (2, None), (4, 4), (6, 4), (8, 4)]), 8)

    def test_duplicate_time_and_invalid_values(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "sample.csv"
            for row in ("0,4,4", "2,NaN,4", "3,4,4", "2,4", "2,4,4,4"):
                with self.subTest(row=row):
                    path.write_text(f"minute,steady,interrupted\n0,4,4\n{row}\n", encoding="utf-8")
                    with self.assertRaises(ValueError):
                        read_runs(path)


if __name__ == "__main__":
    unittest.main()
