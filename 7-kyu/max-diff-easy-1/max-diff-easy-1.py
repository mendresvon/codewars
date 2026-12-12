def max_diff(lst):
    if not lst:
        return 0
    
    max = float('-inf')
    min = float('inf')
    for i in lst:
        if i > max:
            max = i
        if i < min:
            min = i
    
    return max-min