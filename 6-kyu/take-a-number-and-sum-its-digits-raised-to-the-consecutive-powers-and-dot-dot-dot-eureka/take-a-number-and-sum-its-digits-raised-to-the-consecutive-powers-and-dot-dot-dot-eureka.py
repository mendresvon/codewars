def sum_dig_pow(a, b): # range(a, b + 1) will be studied by the function
    res = []
    
    for i in range(a, b+1):
        digits = [int(d) for d in str(i)]
        pow_total = 0
        for idx, val in enumerate(digits):
            pow_total += val**(idx+1)
        if i == pow_total:
            res.append(i)
    
    return res