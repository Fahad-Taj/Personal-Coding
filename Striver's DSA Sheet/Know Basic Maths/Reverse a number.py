# Given an integer N return the reverse of the given number.
def reverse_number(num):
    reversed_number = 0
    while num:
        units_place = num % 10
        reversed_number = reversed_number * 10 + units_place
        num //= 10
    return reversed_number

inputs = [10,1432,1231,8983400,31400,980234]
outputs = list(map(reverse_number, inputs))
print(outputs)