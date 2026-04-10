def favorite_numbers(n):
    if n % 14 == 0:
        return "Alice"
    elif n % 2 == 1 and n % 9 == 0:
        return "Bob"
    else:
        return "Charlie"
    
