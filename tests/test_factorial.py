import sys
import os

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from importlib import import_module

mod = import_module("24_factorial")


class TestFactorial:
    def test_zero(self):
        assert mod.factorial(0) == 1

    def test_one(self):
        assert mod.factorial(1) == 1

    def test_small_number(self):
        assert mod.factorial(5) == 120

    def test_larger_number(self):
        assert mod.factorial(10) == 3628800

    def test_two(self):
        assert mod.factorial(2) == 2

    def test_negative_number(self):
        with pytest.raises(ValueError, match="not defined for negative"):
            mod.factorial(-1)
