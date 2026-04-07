# Given a number ‘N’, find out the sum of the first N natural numbers .
def sum_of_n_numbers(n):
    if n == 0:
        return 0

    return n + sum_of_n_numbers(n - 1)

print(sum_of_n_numbers(10))