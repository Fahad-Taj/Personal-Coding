# Given an integer N, return true if it is a palindrome else return false.
import math 
def is_number_palindrome(num):
    num_string = str(num)
    n = len(num_string)

    left, right = 0, n - 1
    while left < right:
        if num_string[left] != num_string[right]:
            return False
        
        left += 1
        right -= 1

    return True


inputs = [121, 1331, 4555, 12321, 4331, 1290]
outputs = list(map(is_number_palindrome, inputs))
print(outputs)