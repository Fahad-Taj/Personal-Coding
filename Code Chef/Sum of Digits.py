def sum_of_digits(n):
    total = 0
    while n:
        units_place = n % 10
        total += units_place
        n = n // 10
    return total
        
inputs = [10,20,123,34,89,123]
print(list(map(sum_of_digits, inputs)))