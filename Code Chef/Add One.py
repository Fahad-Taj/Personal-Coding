def add_one(number):
    string_number = str(number)
    string_number = list(reversed(string_number))
    
    carry = 1
    final_number = []
    for digit in string_number:
        int_digit = int(digit)
        total = int_digit + carry
        digits_place = total % 10
        carry = total // 10
        final_number.append(str(digits_place))
    
    if carry != 0:
        final_number.append(str(carry))
    return "".join(reversed(final_number))
        
print(add_one(99))
print(add_one(599))
print(add_one(10000000000000000000))
print(add_one(549843954323494990404))