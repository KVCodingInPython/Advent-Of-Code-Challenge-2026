def passwordGenerator(seed, start, length): # Seed : String, start : int, length : int
    s = seed
    pointer = 0
    total_length = start + 100000000000000 + length
    while len(s) < total_length:
        i = pointer
        # Repeatedly obtaining all chars needed at current step in string based off pointer's value and appending to 't'.
        # Reversing the string so start at rightmost char at current step
        while i >= 0:
            s += s[pointer + i]
            i -= 1
            

        pointer += 1

    print(s)
    end_point = total_length
    start_point = (start + 100000000000000) - 1
    password_str = s[start_point: end_point - 1]

    return password_str


print(passwordGenerator("abcde", 60, 8))







    

        
