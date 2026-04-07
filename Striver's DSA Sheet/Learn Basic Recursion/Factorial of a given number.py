# Given a number X,  print its factorial.

def factorial(x):
    if x == 0:
        return 1
    
    return x * factorial(x - 1)

print(factorial(0))
print(factorial(1))
print(factorial(2))
print(factorial(3))
print(factorial(4))
print(factorial(5))
print(factorial(6))
print(factorial(7))
print(factorial(8))
print(factorial(9))
print(factorial(10))
print(factorial(11))
print(factorial(12))
print(factorial(13))