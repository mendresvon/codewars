def solve(s):
    lower_c = 0
    upper_c = 0
    num_c = 0
    other_c = 0
    
    for c in s:
        if c.isalpha():
            if c.islower():
                lower_c += 1
            else:
                upper_c += 1
        elif c.isdigit():
            num_c += 1
        else:
            other_c += 1
    
    return [upper_c, lower_c, num_c, other_c]