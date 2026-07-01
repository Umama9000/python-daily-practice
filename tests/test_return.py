import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from importlib import import_module

mod = import_module("14_return")


class TestSquare:
    def test_positive_number(self):
        assert mod.square(4) == 16

    def test_zero(self):
        assert mod.square(0) == 0

    def test_negative_number(self):
        assert mod.square(-3) == 9

    def test_float(self):
        assert mod.square(2.5) == 6.25


class TestCube:
    def test_positive_number(self):
        assert mod.cube(3) == 27

    def test_zero(self):
        assert mod.cube(0) == 0

    def test_negative_number(self):
        assert mod.cube(-2) == -8

    def test_float(self):
        assert mod.cube(2.0) == 8.0
