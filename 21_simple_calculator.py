try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
except ValueError as e:
    print(f"Invalid input - please enter whole numbers: {e}")
    raise SystemExit(1)

print(a + b)
print(a - b)

