import argparse
import os
from time import time
from datetime import datetime

from .modules.validateDelivery import DeliveryValidator
from .modules.optimize import optimize
from .modules.logger_config import setup_logger

import logging # https://realpython.com/python-logging/
setup_logger()

def timer_func(func): # https://www.geeksforgeeks.org/python/timing-functions-with-decorators-python/
    # This function shows the execution time of
    # the function object passed
    def wrap_func(*args, **kwargs):
        t1 = time()
        start = datetime.now()
        result = func(*args, **kwargs)
        t2 = time()
        end = datetime.now()
        logging.info(f'Function {func.__name__!r} executed in {(t2-t1):.4f}s\n' + ('='*60)+'\n')
        print(f'\nRun started\n {start}\nRun ended\n {end} (duration {(t2-t1):.4f}s)\n')
        return result
    return wrap_func


def mainOptimize(deliveries:DeliveryValidator, depotLat:float, depotLong:float, objective:str, mode:str):
    optimize(deliveries, depotLat, depotLong, objective, mode)


def build_parser(): # https://www.datacamp.com/tutorial/python-argparse?dc_referrer=https%3A%2F%2Fduckduckgo.com%2F
    parser = argparse.ArgumentParser(description="something")

    # arguments
    parser.add_argument('depotLat', type=float, help='The latitude of the depot(where the route starts and ends)')
    parser.add_argument('depotLong', type=float, help='The longitude of the depot(where the route starts and ends)')
    parser.add_argument('objective', choices=['fastest', 'cheapest', 'greenest'],help = 'The main objective of the route')
    parser.add_argument('mode', choices=['car', 'bike', 'walk'],help='The mode of transport')



    return parser

@timer_func
def main():
    logging.info('start')

    parser = build_parser()
    args = parser.parse_args()


    # Validate depot latitude and longitude ranges
    if not (-90 <= args.depotLat <= 90):
        parser.error(f"{args.depotLat} is not within the range of latitude (-90 to 90)")
    if not (-180 <= args.depotLong <= 180):
        parser.error(f"{args.depotLong} is not within the range of longitude (-180 to 180)")

    logging.info(f"Parameters: Depot = ({args.depotLat},{args.depotLong}), Objective = {args.objective}, Mode = {args.mode}")
    logging.info(f"Static Parameters: Input file = deliveries.csv, Priority weights = (High: 0.6, Medium: 1.0, Low: 1.2)\n")

    print('-----RUN SUMMARY-----')
    print(f"Parameters:\n Depot = ({args.depotLat},{args.depotLong})\n Objective = {args.objective}\n Mode = {args.mode}\n")
    print(f"Static Parameters:\n Input file = deliveries.csv\n Priority weights = (High: 0.6, Medium: 1.0, Low: 1.2)\n")

    deliveries = DeliveryValidator()
    mainOptimize(deliveries, args.depotLat, args.depotLong, args.objective, args.mode)

    logging.info('end')




if __name__ == "__main__":
    main()