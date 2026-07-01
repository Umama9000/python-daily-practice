from utils import get_int_input

number = 7
guess = get_int_input("Guess: ")

if guess == number:
    print("Correct")
else:
    print("Wrong")
