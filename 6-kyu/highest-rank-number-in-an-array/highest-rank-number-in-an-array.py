from collections import Counter
def highest_rank(arr):
    # count the number of occurences
    # loop through the num, occurences one by one. tracking the max
    count = Counter(arr)
    
    max_c = 0
    max_n = 0
    for n,c in count.items():
        if c > max_c:
            max_c = c
            max_n = n
        elif c == max_c:
            max_n = max(n, max_n)
        
    return max_n