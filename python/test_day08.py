import unittest
from pathlib import Path

from day08 import part1, part2

EXAMPLE = Path(__file__).parent.parent / "inputs" / "day08_example.txt"


class TestDay08(unittest.TestCase):
    def test_part1_example(self):
        self.assertEqual(part1(EXAMPLE.read_text()), "dceacbed")

    def test_part2_example(self):
        self.assertEqual(part2(EXAMPLE.read_text()), "edebcaac")
