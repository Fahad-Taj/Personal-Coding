# Given a string, check if the string is palindrome or not. A string is said to be palindrome if the reverse of the string is the same as the string.
def is_palindrome(string, left, right):
    if left >= right:
        return True

    return string[left] == string[right] and is_palindrome(string, left + 1, right - 1)

string = "ABCDCBA"
string2 = "Fahad"
print(is_palindrome(string, 0, len(string) - 1))
print(is_palindrome(string2, 0, len(string2) - 1))


