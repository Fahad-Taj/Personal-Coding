def wordle(hidden_word, guess_word):
    string_m = ""
    for char_hidden, char_guess in zip(hidden_word, guess_word):
        if char_hidden == char_guess:
            string_m += "G"
        else:
            string_m += "B"

    return string_m

print(wordle("ABCDE", "EDCBA"))
    