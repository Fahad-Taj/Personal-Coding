# Given two integers N1 and N2, find their greatest common divisor.

def gcd(num1, num2):
    if num2 > num1:
        return gcd(num2, num1)
    
    if num2 == 1:
        return 1
    elif num2 == 0:
        return num1
    
    return gcd(num2, num1 % num2)

inputs = [(11, 13), (9, 12), (105, 432), (1, 10)]
outputs = list(map(lambda x: gcd(x[0], x[1]), inputs))
print(outputs)

# Bonus question: Find the GCD of a list of numbers
def gcd_list(array):
    if not array:
        return None

    greatest_common_divisor = array[0]
    for i in range(1, len(array)):
        greatest_common_divisor = gcd(array[i], greatest_common_divisor)

    return greatest_common_divisor

print(gcd_list([12, 18, 24]))
