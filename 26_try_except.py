try:
    x = int(input("Enter: "))
    print(x)
except ValueError as e:
    print(f"Invalid input: {e}")
except KeyboardInterrupt:
    print("\nInput cancelled by user.")
except Exception as e:
    print(f"Unexpected error: {e}")
    raise
