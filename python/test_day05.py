import unittest
from pathlib import Path

from day05 import press, parse, part1, press_limited, part2

EXAMPLE = Path(__file__).parent.parent / "inputs" / "day05_example.txt"


class TestDay05(unittest.TestCase):
    def test_press_multiply(self):
        self.assertEqual(press("*11", 123), 1353)

    def test_press_divide(self):
        self.assertEqual(press("/11", 123), 11)

    def test_press_swap(self):
        self.assertEqual(press("1->8", 101), 808)

    def test_press_octal(self):
        self.assertEqual(press("oct", 123), 173)

    def test_press_backspace(self):
        self.assertEqual(press("bksp", 123), 12)

    def test_press_number(self):
        self.assertEqual(press("7", 1), 17)
        self.assertEqual(press("7", 0), 7)

    def test_parse(self):
        self.assertEqual(
            parse("[9] [*9] [/2] [1->9] [oct] [bksp]\n"),
            ["9", "*9", "/2", "1->9", "oct", "bksp"],
        )

    def test_part1_example(self):
        self.assertEqual(part1(EXAMPLE.read_text()), 4268)

    def test_press_limited(self):
        self.assertEqual(press_limited("*2", 4096), 8192)
        self.assertEqual(press_limited("*2", 8192), 8192)

    def test_part2_example(self):
        self.assertEqual(part2(EXAMPLE.read_text()), 35332647)
