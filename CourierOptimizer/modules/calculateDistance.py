import math
import numpy as np

# https://www.geeksforgeeks.org/dsa/haversine-formula-to-find-distance-between-two-points-on-a-sphere/
def calcDistance(lat1, lon1, lat2, lon2):
    # Find distance between latitudes and longditudes
    dLat = (lat2 - lat1) * math.pi / 180.0
    dLon = (lon2 - lon1) * math.pi / 180.0

    # convert from decrees to radians
    lat1 = (lat1) * math.pi / 180.0
    lat2 = (lat2) * math.pi / 180.0

    # apply formulae
    a = (pow(math.sin(dLat / 2), 2) + 
         pow(math.sin(dLon / 2), 2) * 
             math.cos(lat1) * math.cos(lat2));
    earthRadius = 6371
    c = 2 * math.asin(math.sqrt(a))
    return earthRadius * c

# Distance matrix, a 2D array containing the distances between all the different customer locations
# https://github.com/Soso2509/Evolutionary-AI_gruppe_gruppe9/blob/main/prob3/2.prob3_kode/aco_program.py
def getDistances(nrDeliveries, deliveries):
    distance_matrix = np.zeros((nrDeliveries, nrDeliveries))
    
    for i in range(nrDeliveries):
        for j in range(nrDeliveries):
            distance_matrix[i, j] = calcDistance(deliveries[i]['latitude'], deliveries[i]['longitude'],deliveries[j]['latitude'],deliveries[j]['longitude'])
    
    return distance_matrix