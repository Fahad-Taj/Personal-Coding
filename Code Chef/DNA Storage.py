def encode_binary_string(binary_string, length_of_sequence):
    DNA_string = ""

    for i in range(0, length_of_sequence, 2):
        binary_chars = binary_string[i:i+2]
        if binary_chars == "00":
            DNA_string += "A"
        elif binary_chars == "01":
            DNA_string += "T"
        elif binary_chars == "10":
            DNA_string += "C"
        else:
            DNA_string += "G"
            
    return DNA_string


print(encode_binary_string("00", 2))
print(encode_binary_string("0011", 4))
print(encode_binary_string("101010", 6))
print(encode_binary_string("1001", 4))