import csv

from modules.validateDelivery import DeliveryValidator
from modules.calculateDistance import getDistances
from modules.staticValues import getPriorityWeight, getModeValues

#depotLat, depotLon = 59.9139, 10.7522  # Example coordinates for Oslo center
#mode = 'car'
#objective = 'fastest'

def writeRouteFile(list): # https://www.geeksforgeeks.org/python/working-csv-files-python/
        # name of fields
        fields = ['stop', 'customer', 'distance', 'cumulative_distance', 'eta','cost','co2']
        # csv-filename
        fileName = 'route.csv'

        # writing to csv file
        with open(fileName, 'w') as csvfile:
            # creating a csv dict writer object
            writer = csv.DictWriter(csvfile, fieldnames=fields)
            # writing headers (field names)
            writer.writeheader()
            # writing data rows
            writer.writerows(list)

def consoleSummary():
    pass

def routeStop(stop,customer,distance,cDistance,eta,cost,co2):
    return {"stop": stop,"customer":customer,"distance": distance,"cumulative_distance":cDistance,"eta":eta,"cost":cost,"co2":co2}

lRoute = {"stop": 1,"customer":"test","distance": 4.2,"cumulative_distance":22.5,"eta":3.2,"cost":50,"co2":30}


def optimize(valid, depotLat, depotLong, objective, mode):
    deliveries = [{'customer': 'Depot', 'latitude': depotLat, 'longitude': depotLong}] +  valid.validDeliveries # https://www.geeksforgeeks.org/python/python-perform-append-at-beginning-of-list/
    distances = getDistances(len(deliveries), deliveries)

    total_distance = 0
    visited = []
    route =[]
    mSpeed, mCost, mCO2 = getModeValues(mode)

    route.append(routeStop(0,'depot',0,total_distance,0,0,0))
    visited.append(deliveries[0])

    while len(visited) < len(deliveries):
        lastStop = visited[-1]
        lastStop_index = deliveries.index(lastStop)

        max_pro = 0
        next_stop = None

        for i in range(0, len(deliveries)):
            if deliveries[i] not in visited:
                distance = distances[lastStop_index][i]
                pro = distance * getPriorityWeight(deliveries[i])
                if next_stop is None or pro < max_pro:
                    max_pro = pro
                    next_stop = deliveries[i]
                    stepDistance = distance

        visited.append(next_stop)

        stopNr = visited.index(next_stop)
        customer = next_stop['customer']
        total_distance += stepDistance
        stepETA = stepDistance / mSpeed
        stepCost = mCost * stepDistance
        stepCO2 = mCO2 * stepDistance

        route.append(routeStop(stopNr,customer,stepDistance,total_distance,stepETA,stepCost,stepCO2))

    distanceDepot = distances[deliveries.index(visited[-1])][0]
    total_distance += distanceDepot

    route.append(routeStop((len(visited)),'depot',distanceDepot,total_distance,(distanceDepot/mSpeed),(mCost*distanceDepot),(mCO2*distanceDepot)))

    writeRouteFile(route)

