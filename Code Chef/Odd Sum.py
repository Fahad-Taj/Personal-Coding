def odd_sum(n):
    if n == 1 or n == 2:
        return 1
    
    return 1 + (n-2)*(n-1)

print(odd_sum(3))