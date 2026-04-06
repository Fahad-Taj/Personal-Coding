def findLargestOddSubstring(num):
    ptr = None
    for i, digit in enumerate(num):
        if int(digit) % 2 == 1:
            ptr = i

    return -1 if ptr == None else num[:ptr+1]

