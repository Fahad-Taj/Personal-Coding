# Given an integer N, write a program to print numbers from N to 1. 

def print_from_n_to_1(num):
    if num == 0:
        return

    print(num)
    print_from_n_to_1(num - 1)

print_from_n_to_1(10)