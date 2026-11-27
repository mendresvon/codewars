def up_array(arr):
    if not arr or any(type(x) is not int or x>9 or x<0 for x in arr):
        return None
    
    for i in range(len(arr)-1, -1, -1):
        if arr[i] < 9:
            arr[i] += 1
            return arr
        arr[i] = 0
    
    return [1] + arr