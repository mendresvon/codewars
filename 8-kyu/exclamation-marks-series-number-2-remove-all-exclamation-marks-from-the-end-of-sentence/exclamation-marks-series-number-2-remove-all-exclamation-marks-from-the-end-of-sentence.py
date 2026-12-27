def remove(st):
    end = len(st) - 1
    
    while st[end] == '!':
        end -= 1
    
    return st[:end+1]