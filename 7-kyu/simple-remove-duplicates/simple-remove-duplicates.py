def solve(arr):
    seen = []
    
    for element in arr[::-1]:
        if element not in seen:
            seen.append(element)
    
    return seen[::-1]