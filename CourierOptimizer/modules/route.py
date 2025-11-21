def find_route(listDeliver, distances):
    total_distance = 0
    visited = []
    
    route = [listDeliver[0]]  # Start from the depot
    visited.append(listDeliver[0])
    while len(visited) < len(listDeliver):
        lastStop = visited[-1]
        lastStop_index = listDeliver.index(lastStop)
        
        min_distance = 0
        next_stop = None

        for i in range(0, len(listDeliver)):
            if listDeliver[i] not in visited:
                distance = distances[lastStop_index][i]
                if next_stop is None or distance < min_distance:
                    min_distance = distance
                    next_stop = listDeliver[i]
        
        print(f"Next stop: {next_stop['customer']} at distance {round(min_distance, 2)} km")
        route.append(next_stop)
        visited.append(next_stop)
        total_distance += min_distance
    
    route.append(listDeliver[0])  # Return to depot
    total_distance += distances[listDeliver.index(visited[-1])][0]  # Distance back to depot
    print(f"Last stop: {listDeliver[0]['customer']} at distance {round(distances[listDeliver.index(visited[-1])][0], 2)} km")

    return route, total_distance