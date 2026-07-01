from utils import get_int_input, is_positive

num = get_int_input("Enter number: ")

if is_positive(num):
    print("Positive")
else:
    print("Negative")
