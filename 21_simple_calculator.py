def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))

    print(add(a, b))
    print(subtract(a, b))

