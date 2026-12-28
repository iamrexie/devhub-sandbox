import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from toolbox.core import normalize_spaces, slugify


class TestCore(unittest.TestCase):
    def test_normalize_spaces(self):
        self.assertEqual(normalize_spaces("  hello   devhub \n "), "hello devhub")

    def test_slugify_basic_lowercase(self):
        self.assertEqual(slugify("Hello DevHub World"), "hello-devhub-world")

    def test_slugify_strips_punctuation_and_non_ascii(self):
        self.assertEqual(slugify("Hello, World! v2.0"), "hello-world-v20")
        self.assertEqual(slugify("测试 Title 标题 123"), "title-123")

    def test_slugify_collapses_spaces_and_hyphens_and_strips_edges(self):
        self.assertEqual(slugify("  --a   --  b--  "), "a-b")

    def test_slugify_empty_and_invalid_raises_value_error(self):
        for invalid in ("", "   ", "!!!"):
            with self.assertRaises(ValueError):
                slugify(invalid)


if __name__ == "__main__":
    unittest.main()
