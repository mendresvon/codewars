def mxdiflg(a1, a2):
    if not a1 or not a2:
        return -1
    
    a1_l = [len(n) for n in a1]
    a2_l = [len(n) for n in a2]
    
    pos1 = abs(max(a1_l) - min(a2_l))
    pos2 = abs(max(a2_l) - min(a1_l))
    
    return max(pos1, pos2)