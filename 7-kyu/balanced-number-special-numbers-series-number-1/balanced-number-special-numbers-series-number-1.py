def balanced_num(number):
    num = str(number)
    n = len(num)
    if n % 2 == 1:
        mid = n // 2
        l_sum = sum(int(x) for x in num[:mid])
        r_sum = sum(int(y) for y in num[mid+1:])
    else:
        l_mid, r_mid = n//2-1, n//2
        l_sum = sum(int(x) for x in num[:l_mid])
        r_sum = sum(int(y) for y in num[r_mid+1:])
    return "Balanced" if l_sum == r_sum else "Not Balanced"