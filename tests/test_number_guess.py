import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from importlib import import_module

mod = import_module("22_number_guess")


class TestCheckGuess:
    def test_correct_guess(self):
        assert mod.check_guess(7, 7) == "Correct"

    def test_too_low(self):
        assert mod.check_guess(3, 7) == "Too low"

    def test_too_high(self):
        assert mod.check_guess(10, 7) == "Too high"

    def test_off_by_one_low(self):
        assert mod.check_guess(6, 7) == "Too low"

    def test_off_by_one_high(self):
        assert mod.check_guess(8, 7) == "Too high"

    def test_negative_numbers(self):
        assert mod.check_guess(-5, -3) == "Too low"

    def test_zero_target(self):
        assert mod.check_guess(0, 0) == "Correct"
