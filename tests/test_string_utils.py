import unittest

from team_utils import slugify, truncate


class SlugifyTest(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello, Git World!"), "hello-git-world")

    def test_strips_edge_separators(self):
        self.assertEqual(slugify("  --Feature Branch--  "), "feature-branch")

    def test_empty(self):
        self.assertEqual(slugify(""), "")


class TruncateTest(unittest.TestCase):
    def test_short_text_unchanged(self):
        self.assertEqual(truncate("short", 10), "short")

    def test_long_text_truncated_to_max_length(self):
        result = truncate("Git collaboration", 10)
        self.assertEqual(result, "Git col...")
        self.assertEqual(len(result), 10)

    def test_custom_suffix(self):
        self.assertEqual(truncate("abcdefgh", 5, suffix="~"), "abcd~")

    def test_short_text_fits_even_if_max_length_smaller_than_suffix(self):
        self.assertEqual(truncate("a", 2), "a")
        self.assertEqual(truncate("", 0), "")

    def test_max_length_smaller_than_suffix(self):
        with self.assertRaises(ValueError):
            truncate("abcdef", 2)


if __name__ == "__main__":
    unittest.main()
