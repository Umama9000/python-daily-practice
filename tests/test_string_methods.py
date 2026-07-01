import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from importlib import import_module

mod = import_module("20_string_methods")


class TestToUpper:
    def test_lowercase(self):
        assert mod.to_upper("hello") == "HELLO"

    def test_mixed_case(self):
        assert mod.to_upper("Hello World") == "HELLO WORLD"

    def test_already_upper(self):
        assert mod.to_upper("ABC") == "ABC"

    def test_empty_string(self):
        assert mod.to_upper("") == ""


class TestToCapitalize:
    def test_lowercase(self):
        assert mod.to_capitalize("hello") == "Hello"

    def test_all_lowercase(self):
        assert mod.to_capitalize("python practice") == "Python practice"

    def test_empty_string(self):
        assert mod.to_capitalize("") == ""


class TestGetLength:
    def test_simple_string(self):
        assert mod.get_length("hello") == 5

    def test_empty_string(self):
        assert mod.get_length("") == 0

    def test_with_spaces(self):
        assert mod.get_length("python practice") == 15


class TestCountVowels:
    def test_simple_word(self):
        assert mod.count_vowels("hello") == 2

    def test_all_vowels(self):
        assert mod.count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert mod.count_vowels("xyz") == 0

    def test_mixed_case(self):
        assert mod.count_vowels("HELLO") == 2

    def test_empty_string(self):
        assert mod.count_vowels("") == 0
