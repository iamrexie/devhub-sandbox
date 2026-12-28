import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from toolbox.core import get_env_flag, normalize_spaces


class TestCore(unittest.TestCase):
    def test_normalize_spaces(self):
        self.assertEqual(normalize_spaces("  hello   devhub \n "), "hello devhub")

    def test_get_env_flag_truthy(self):
        for val in ("1", "true", "TRUE", "  True \n", " 1 ", "yes", "YES", "  Yes \t"):
            self.assertTrue(get_env_flag(val))

    def test_get_env_flag_falsy(self):
        for val in ("0", "false", "FALSE", "  False \t", " 0 ", "no", "NO", "  No \n"):
            self.assertFalse(get_env_flag(val))

    def test_get_env_flag_invalid_raises(self):
        for val in ("", "   ", "maybe", "2"):
            with self.assertRaises(ValueError):
                get_env_flag(val)


if __name__ == "__main__":
    unittest.main()
