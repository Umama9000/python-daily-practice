from utils import get_int_input, is_even, is_positive

n = get_int_input("Enter number: ")

if is_positive(n):
    if is_even(n):
        print("Even")
    else:
        print("Odd")
