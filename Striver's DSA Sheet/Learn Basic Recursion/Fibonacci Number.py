# Given an integer N. Print the Fibonacci series up to the Nth term.
def print_fibonacci(n, a=0, b=1):
    if n == 0:
        return
    
    print(a, end=" ")
    print_fibonacci(n-1, b, a+b)


print_fibonacci(7)

