# Understand the question carefully, go through hints. 
# Question Description is misleading

def minimum_number_of_insertions(binary_string, num_chars):
    consecutive_chars = 0
    ptr = 1
    while ptr < num_chars:
        if binary_string[ptr] == binary_string[ptr - 1]:
            consecutive_chars += 1
        
        ptr += 1

    return consecutive_chars