from modules.validateDelivery import DeliveryValidator
from modules.calculateDistance import calcDistance, getDistances
from modules.route import find_route
from modules.logger_config import setup_logger

import logging
setup_logger()

depotLat, depotLon = 59.9139, 10.7522  # Example coordinates for Oslo center

deliveries = [{'customer': 'Depot', 'latitude': depotLat, 'longitude': depotLon, 'priority': 'depot', 'weight_kg': 0.0}] + DeliveryValidator().validDeliveries # https://www.geeksforgeeks.org/python/python-perform-append-at-beginning-of-list/

nr_deliveries = len(deliveries)

distance_matrix = getDistances(nr_deliveries, deliveries)

route, totalDistance = find_route(deliveries, distance_matrix)


print()
print("Route:")
for stop in route:
    print(f"{stop['customer']} Cordinates: ({stop['latitude']}, {stop['longitude']})")
logging.info(f"Total distance traveled: {round(totalDistance, 2)} km")