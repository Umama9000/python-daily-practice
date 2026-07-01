try:
    with open("data.txt", "w") as f:
        f.write("Python practice")
    print("File saved")
except PermissionError as e:
    print(f"Permission denied: {e}")
except IOError as e:
    print(f"File error: {e}")

