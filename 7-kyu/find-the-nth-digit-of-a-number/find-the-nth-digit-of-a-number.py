def find_digit(num, nth):
    if nth <= 0:
        return -1
    
    num = f"{abs(num):0{nth}}"
    
    return int(num[-nth])