import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from importlib import import_module

mod = import_module("23_palindrome")


class TestReverseString:
    def test_simple_word(self):
        assert mod.reverse_string("hello") == "olleh"

    def test_palindrome_word(self):
        assert mod.reverse_string("madam") == "madam"

    def test_empty_string(self):
        assert mod.reverse_string("") == ""

    def test_single_char(self):
        assert mod.reverse_string("a") == "a"

    def test_sentence(self):
        assert mod.reverse_string("abc def") == "fed cba"


class TestIsPalindrome:
    def test_palindrome_word(self):
        assert mod.is_palindrome("madam") is True

    def test_not_palindrome(self):
        assert mod.is_palindrome("hello") is False

    def test_empty_string(self):
        assert mod.is_palindrome("") is True

    def test_single_char(self):
        assert mod.is_palindrome("x") is True

    def test_even_length_palindrome(self):
        assert mod.is_palindrome("abba") is True

    def test_even_length_not_palindrome(self):
        assert mod.is_palindrome("abcd") is False
