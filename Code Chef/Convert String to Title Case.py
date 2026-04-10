def convert_to_tite_case(s:str) -> str:
    words = s.split()
    
    for i, word in enumerate(words):
        if word.isupper():
            continue
        else:
            words[i] = word.title()
            
    return " ".join(words)
            

print(convert_to_tite_case("hello world"))
print(convert_to_tite_case("this is a CODECHEF problem"))
print(convert_to_tite_case("WELCOME to the jUNGLE"))
print(convert_to_tite_case("the quick BROWN fOx"))
print(convert_to_tite_case("programming in PYTHON"))