def sort_by_frequency(s: str) -> str:
    freq_map = {}
    
    for char in s:
        freq_map[char] = freq_map.get(char, 0) + 1
    
    sorted_items = sorted(freq_map.items(), key=lambda item: item[1], reverse=True)
    
    final_string = []
    for char, count in sorted_items:
        final_string.append(char * count)
        
    return "".join(final_string)

print(sort_by_frequency("CookBook"))  # "oooBCk" or similar