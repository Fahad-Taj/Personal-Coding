# Given an integer N, return all divisors of N.
def get_divisors(num):
    if num == 0:
        return []
    if num == 1:
        return [1]

    divisors = []
    i = 1
    while i*i <= num:
        if num % i == 0:
            if i == num // i:
                divisors.append(i)
            else:
                divisors.extend([i, num // i])

        i += 1
    
    return divisors

inputs = [36, 12]
outputs = list(map(get_divisors, inputs))
print(outputs)
    