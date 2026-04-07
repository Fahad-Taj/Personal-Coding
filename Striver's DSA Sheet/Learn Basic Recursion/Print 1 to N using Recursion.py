# Given an integer N, write a program to print numbers from 1 to N. 
def print_till_n(num):
    if num == 0:
        return

    print_till_n(num - 1)
    print(num)

print_till_n(10)
