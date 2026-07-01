try:
    n = int(input("Enter number: "))
except ValueError as e:
    print(f"Invalid input - please enter a whole number: {e}")
    raise SystemExit(1)

if n < 0:
    print("Error: factorial is not defined for negative numbers.")
    raise SystemExit(1)

fact = 1

for i in range(1, n + 1):
    fact *= i

print(fact)
