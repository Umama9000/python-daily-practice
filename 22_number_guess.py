def check_guess(guess, target):
    if guess == target:
        return "Correct"
    elif guess < target:
        return "Too low"
    else:
        return "Too high"


if __name__ == "__main__":
    number = 7
    guess = int(input("Guess: "))
    print(check_guess(guess, number))
