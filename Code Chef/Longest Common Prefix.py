def findPrefix(str1, str2):
    ptr = 0
    for char1, char2 in zip(str1, str2):
        if char1 == char2:
            ptr += 1
        else:
            break
    
    return str1[:ptr]
    

def longestCommonPrefix(strs):
    n = len(strs)
    prefix = strs[0]

    for i in range(1, n):
        string = strs[i]
        prefix = findPrefix(prefix, string)

    return prefix

strs = ["interview", "internet", "internal", "interval"]
strs2 = ["apple", "ape", "april"]

print(longestCommonPrefix(strs))
print(longestCommonPrefix(strs2))