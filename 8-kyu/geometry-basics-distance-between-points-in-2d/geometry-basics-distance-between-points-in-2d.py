def distance_between_points(a, b):
    x_diff = abs(a.x - b.x)
    y_diff = abs(a.y - b.y)
    
    return (x_diff**2 + y_diff**2) ** (1/2)