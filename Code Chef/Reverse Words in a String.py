def reverseWords(s:str):
    s = s.strip()
    n = len(s)
    ptr = 0
    
    words = []
    word_start_ptr = None
    word_end_ptr = None

    while ptr < n:
        if s[ptr] != " ":
            if word_start_ptr == None:
                print(f"Ptr: {ptr}, s[ptr]: {s[ptr]}")
                word_start_ptr = ptr
        else:
            if word_start_ptr == None and word_end_ptr == None:
                pass
            elif word_end_ptr == None:
                word_end_ptr = ptr
                print(f"Second: Ptr: {ptr}, s[ptr]: {s[ptr]}")
                print("Word: ", s[word_start_ptr:word_end_ptr])
                words.append(s[word_start_ptr:word_end_ptr])
                word_start_ptr = None
                word_end_ptr = None            
    
        ptr += 1

    words.append(s[word_start_ptr:word_end_ptr])

    final_string = ""
    for i in range(len(words) - 1, -1, -1):
        final_string += words[i] + " "

    return final_string[:-1]

print(reverseWords("OpenAI   creates amazing   AI   models  "))
print(reverseWords("Data  Science is fun"))
        