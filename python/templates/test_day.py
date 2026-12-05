import unittest
from pathlib import Path

from dayNN import part1

EXAMPLE = Path(__file__).parent.parent / "inputs" / "dayNN_example.txt"


class TestDayNN(unittest.TestCase):
    def test_part1_example(self):
        self.assertEqual(part1(EXAMPLE.read_text()), 0)
