"""Shared utility functions for python-daily-practice exercises."""


def get_int_input(prompt="Enter number: "):
    """Read an integer from user input with error handling."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def get_str_input(prompt="Enter text: "):
    """Read a string from user input."""
    return input(prompt)


def show_type(value, name=None):
    """Display the type of a value, optionally with its name."""
    if name:
        print(f"{name}: {type(value)}")
    else:
        print(type(value))


def is_positive(n):
    """Return True if n is positive."""
    return n > 0


def is_even(n):
    """Return True if n is even."""
    return n % 2 == 0


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards."""
    return text == text[::-1]


def factorial(n):
    """Calculate the factorial of n."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def sum_range(start, end):
    """Calculate the sum of integers from start to end (exclusive)."""
    total = 0
    for i in range(start, end):
        total += i
    return total


def write_file(filename, content):
    """Write content to a file using a context manager."""
    with open(filename, "w") as f:
        f.write(content)
