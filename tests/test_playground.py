import unittest

from playground.farewell import farewell
from playground.greeting import greet


class PlaygroundTest(unittest.TestCase):
    def test_greet(self):
        self.assertIn("git", greet("git"))

    def test_farewell(self):
        self.assertIn("git", farewell("git"))


if __name__ == "__main__":
    unittest.main()
