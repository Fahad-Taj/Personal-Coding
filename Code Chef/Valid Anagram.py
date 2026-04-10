def isAnagram(s, t):
    # write your code here...
    if len(s) != len(t):
        return False
    
    freq_map = {}
    for char in s:
        freq_map[char] = freq_map.get(char, 0) + 1
        
    for char in t:
        freq_map[char] = freq_map.get(char, 0) - 1
        
    for val in freq_map.values():
        if val != 0:
            return False
            
    return True
    