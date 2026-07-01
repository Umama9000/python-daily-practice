def reverse_string(text):
    return text[::-1]


def is_palindrome(text):
    return text == text[::-1]


if __name__ == "__main__":
    word = input("Enter word: ")

    rev = reverse_string(word)
    print(rev)

    if is_palindrome(word):
        print("Yes")

