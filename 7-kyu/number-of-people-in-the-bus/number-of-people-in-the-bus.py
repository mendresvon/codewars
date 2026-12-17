def number(bus_stops):
    curr_count = 0
    
    for stop in bus_stops:
        curr_count += (stop[0] - stop[1])
    
    return curr_count