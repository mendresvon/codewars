def sum_dig_pow(a, b): # range(a, b + 1) will be studied by the function
    res = []
    for i in range(a,b+1):
        pow_total = sum(int(val)**idx for idx, val in enumerate(str(i), 1))
        if pow_total == i:
            res.append(i)
            
    return res