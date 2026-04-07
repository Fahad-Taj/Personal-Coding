# Given an integer N, return true it is an Armstrong number otherwise return false.
def is_armstrong(num):
    num_copy = num
    num_digits = len(str(num))
    total = 0

    while num:
        units_place = num % 10
        total += pow(units_place, num_digits)
        num //= 10
    
    return total == num_copy

inputs = [153, 371, 231]
outputs = list(map(is_armstrong, inputs))
print(outputs)