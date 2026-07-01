number = 7

try:
    guess = int(input("Guess: "))
except ValueError as e:
    print(f"Invalid input - please enter a whole number: {e}")
    raise SystemExit(1)

if guess == number:
    print("Correct")
else:
    print("Wrong")
