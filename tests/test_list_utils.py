import unittest

from team_utils import unique_in_order


class UniqueInOrderTests(unittest.TestCase):
    def test_preserves_first_occurrence_without_changing_input(self):
        items = ["리뷰", "이슈", "리뷰", "PR", "이슈"]
        self.assertEqual(unique_in_order(items), ["리뷰", "이슈", "PR"])
        self.assertEqual(items, ["리뷰", "이슈", "리뷰", "PR", "이슈"])

    def test_accepts_iterator(self):
        self.assertEqual(unique_in_order(iter([3, 2, 3])), [3, 2])

    def test_empty_input(self):
        self.assertEqual(unique_in_order([]), [])

    def test_unhashable_item_raises_type_error(self):
        with self.assertRaises(TypeError):
            unique_in_order([[1], [1]])
