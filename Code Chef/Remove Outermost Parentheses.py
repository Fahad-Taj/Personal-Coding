def remove_outer_parentheses(s):
    # s is a valid parentheses string
    n = len(s)
    opening_brackets = 0
    final_string = ""
    ptr = 0
    primitive_string_start = 0
    while ptr < n:
        operation = 1 if s[ptr] == '(' else -1
        opening_brackets += operation

        if not opening_brackets:
            final_string += s[primitive_string_start + 1 : ptr]
            primitive_string_start = ptr + 1
        
        ptr += 1

    return final_string

print(remove_outer_parentheses("((()))"))
print(remove_outer_parentheses("(()(()))"))
print(remove_outer_parentheses("()()"))
print(remove_outer_parentheses("((())())(()(()))"))
