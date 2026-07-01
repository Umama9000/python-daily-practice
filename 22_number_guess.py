number = 7

try:
    guess = int(input("Guess: "))
except ValueError:
    print("Error: please enter a valid integer")
    raise SystemExit(1)

if guess == number:
    print("Correct")
else:
    print("Wrong")
