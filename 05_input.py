user = input("Enter name: ")
print("Hi", user)

try:
    num = int(input("Enter number: "))
except ValueError as e:
    print(f"Invalid input - please enter a whole number: {e}")
    raise SystemExit(1)

print(num * 2)