import unittest
from pathlib import Path

from day06 import part1

EXAMPLE = Path(__file__).parent.parent / "inputs" / "day06_example.txt"


class TestDay06(unittest.TestCase):
    def test_part1_example(self):
        self.assertEqual(part1(EXAMPLE.read_text()), 6)
