# Given an integer N, check whether it is prime or not. A prime number is a number that is only divisible by 1 and itself and the total number of divisors is 2..

def is_prime(num):
    if num <= 1:
        return False

    i = 2
    while i*i <= num:
        if num % i == 0:
            return False

        i += 1

    return True