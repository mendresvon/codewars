def sum_digits(n : int) -> int:
    n = abs(n)
    res = 0
    while n > 0:
        remainder = n % 10
        res += remainder
        n //= 10
    
    return res