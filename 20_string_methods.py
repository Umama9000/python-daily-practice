def to_upper(text):
    return text.upper()


def to_capitalize(text):
    return text.capitalize()


def get_length(text):
    return len(text)


def count_vowels(text):
    return sum(1 for char in text.lower() if char in "aeiou")


if __name__ == "__main__":
    text = "python practice"

    print(to_upper(text))
    print(to_capitalize(text))
    print(get_length(text))
