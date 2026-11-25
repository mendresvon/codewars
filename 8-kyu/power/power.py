def number_to_pwr(number, p):
    res = 1
    for _ in range(p):
        res *= number
    
    return res