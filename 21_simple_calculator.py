try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
except ValueError:
    print("Error: please enter valid integers")
    raise SystemExit(1)

print(a + b)
print(a - b)

