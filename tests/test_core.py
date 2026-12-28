import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from toolbox.core import format_badge, normalize_spaces


class TestCore(unittest.TestCase):
    def test_normalize_spaces(self):
        self.assertEqual(normalize_spaces("  hello   devhub \n "), "hello devhub")

    def test_format_badge_basic(self):
        self.assertEqual(format_badge("Build Pipeline", "ok"), "[OK] Build Pipeline")

    def test_format_badge_normalizes_whitespace_and_case(self):
        self.assertEqual(
            format_badge("  deploy   job \n\t prod  ", "  passed \t "),
            "[PASSED] deploy job prod",
        )

    def test_format_badge_empty_label_raises(self):
        with self.assertRaises(ValueError):
            format_badge("", "ok")
        with self.assertRaises(ValueError):
            format_badge("   \n\t  ", "ok")

    def test_format_badge_empty_status_raises(self):
        with self.assertRaises(ValueError):
            format_badge("deploy", "")
        with self.assertRaises(ValueError):
            format_badge("deploy", "   \t ")

    def test_format_badge_both_empty_raises(self):
        with self.assertRaises(ValueError):
            format_badge("   ", "   ")


if __name__ == "__main__":
    unittest.main()
