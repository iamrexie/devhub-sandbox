import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from toolbox.core import normalize_spaces


class TestCore(unittest.TestCase):
    def test_normalize_spaces(self):
        self.assertEqual(normalize_spaces("  hello   devhub \n "), "hello devhub")


if __name__ == "__main__":
    unittest.main()
