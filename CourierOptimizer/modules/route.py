def getprobabilityNr(listItem):
    probabilityNr = 0
    
    match listItem['priority']:
            case 'low':
                probabilityNr = 1.2 
            case 'medium':
                probabilityNr = 1 
            case'high':
                probabilityNr = 0.6 
            case _:
                print("No valid priority found")   
    return probabilityNr            

def find_route(listDeliver, distances):
    total_distance = 0
    visited = []
    
    route = [listDeliver[0]]  # Start from the depot
    visited.append(listDeliver[0])
    while len(visited) < len(listDeliver):
        lastStop = visited[-1]
        lastStop_index = listDeliver.index(lastStop)
        
        minCost = 0
        next_stop = None

        for i in range(0, len(listDeliver)):
            if listDeliver[i] not in visited:
                distance = distances[lastStop_index][i]
                cost = distance * getprobabilityNr(listDeliver[i])
                if next_stop is None or cost < minCost:
                    minCost = cost
                    next_stop = listDeliver[i]
                    stepDistance = distance
        
        print(f"Next stop: {next_stop['customer']} at distance {round(stepDistance, 2)} km, cost:{minCost}, priority {next_stop['priority']}")
        route.append(next_stop)
        visited.append(next_stop)
        total_distance += stepDistance
    
    route.append(listDeliver[0])  # Return to depot
    total_distance += distances[listDeliver.index(visited[-1])][0]  # Distance back to depot
    print(f"Last stop: {listDeliver[0]['customer']} at distance {round(distances[listDeliver.index(visited[-1])][0], 2)} km")

    return route, total_distance