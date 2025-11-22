import csv

from modules.validateDelivery import DeliveryValidator
from modules.calculateDistance import getDistances
from modules.staticValues import getPriorityWeight, getModeValues
from modules.formatTime import float_to_hhmm

import logging

#depotLat, depotLon = 59.9139, 10.7522  # Example coordinates for Oslo center
#mode = 'car'
#objective = 'fastest'

def writeRouteFile(list): # https://www.geeksforgeeks.org/python/working-csv-files-python/
        # name of fields
        fields = ['stop', 'customer', 'distance', 'cumulative_distance', 'eta(hh:mm)','cost(NOK)','co2(g)']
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
    return {"stop": stop,"customer":customer,"distance": distance,"cumulative_distance":cDistance,"eta(hh:mm)":eta,"cost(NOK)":cost,"co2(g)":co2}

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
        stepETA = float_to_hhmm(stepDistance / mSpeed)
        stepCost = round(mCost * stepDistance,2)
        stepCO2 = round(mCO2 * stepDistance,2)

        route.append(routeStop(stopNr,customer,round(stepDistance,2),round(total_distance,2),stepETA,stepCost,stepCO2))

    distanceDepot = round(distances[deliveries.index(visited[-1])][0],2)

    total_distance += distanceDepot
    total_time = float_to_hhmm(total_distance/mSpeed)
    total_cost = round(mCost*total_distance,2)
    total_co2 = round(mCO2*total_distance,2)

    # Add depot as the last step of route
    route.append(routeStop((len(visited)),
                'depot',
                distanceDepot,
                round(total_distance,2),
                float_to_hhmm(distanceDepot/mSpeed),
                round(mCost*distanceDepot,2),
                round(mCO2*distanceDepot,2)))


    logging.info('Totals:')
    logging.info(f"  Total stops: {len(visited)}")
    logging.info(f"  Total distance: {round(total_distance,2)} km")
    logging.info(f"  Total time(travel): {total_time} (hh:mm)")
    logging.info(f"  Total cost: {total_cost} NOK")
    logging.info(f"  Total CO2: {total_co2} g\n")

    logging.info('Full route in route.csv\n')
    writeRouteFile(route)

