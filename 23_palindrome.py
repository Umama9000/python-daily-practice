from utils import get_str_input, is_palindrome

word = get_str_input("Enter word: ")

rev = word[::-1]
print(rev)

if is_palindrome(word):
    print("Yes")
