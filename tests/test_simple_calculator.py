import sys
import os

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from importlib import import_module

mod = import_module("21_simple_calculator")


class TestAdd:
    def test_positive_numbers(self):
        assert mod.add(3, 4) == 7

    def test_negative_numbers(self):
        assert mod.add(-1, -2) == -3

    def test_mixed_signs(self):
        assert mod.add(-5, 10) == 5

    def test_zeros(self):
        assert mod.add(0, 0) == 0

    def test_floats(self):
        assert mod.add(1.5, 2.5) == 4.0


class TestSubtract:
    def test_positive_numbers(self):
        assert mod.subtract(10, 3) == 7

    def test_negative_result(self):
        assert mod.subtract(3, 10) == -7

    def test_zeros(self):
        assert mod.subtract(0, 0) == 0


class TestMultiply:
    def test_positive_numbers(self):
        assert mod.multiply(3, 4) == 12

    def test_by_zero(self):
        assert mod.multiply(5, 0) == 0

    def test_negative_numbers(self):
        assert mod.multiply(-2, -3) == 6

    def test_mixed_signs(self):
        assert mod.multiply(-2, 3) == -6


class TestDivide:
    def test_even_division(self):
        assert mod.divide(10, 2) == 5.0

    def test_float_division(self):
        assert mod.divide(7, 2) == 3.5

    def test_negative_division(self):
        assert mod.divide(-6, 3) == -2.0

    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            mod.divide(10, 0)
