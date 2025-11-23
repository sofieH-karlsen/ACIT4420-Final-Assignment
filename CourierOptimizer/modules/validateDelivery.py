import csv
import ast
import re
import sys

import logging

class DeliveryValidator:
    """ Class read and validate the CSV data"""
    def __init__(self, file_path="deliveries.csv"):
        self.file_path = file_path
        self.total_rows,self.valid_count,self.reject_count, self.validDeliveries = self.validDeliveries()


    def validDeliveries(self):
        try:
            with open(self.file_path, mode='r') as file:
                csv_reader = csv.DictReader(file)  # Create DictReader
                total_rows = 0
                validRows = []  # List to store dictionaries
                nonValidRows = [] # List to store the rows with non-valid data
                for idx, row in enumerate(csv_reader, start=1):
                    # track total rows read from the CSV
                    total_rows +=1
                    if (self.isFloat(row['latitude'])) and (self.isFloat(row['longitude'])) and (self.isFloat(row['weight_kg'])):
                        row['latitude'] = self.stringToNumber(row['latitude'])
                        row['longitude'] = self.stringToNumber(row['longitude'])
                        row['weight_kg'] = self.stringToNumber(row['weight_kg'])

                        if (self.validCustomer(row['customer'])) and (self.validLatLong(row['latitude'],row['longitude'])) and (self.validWeight(row['weight_kg'])) and (self.validPriority(row['priority'])):
                            validRows.append(row)
                        else:
                            logging.info(f"Row {idx} Skipped because of non-valid data, added to rejected.csv\n")
                            nonValidRows.append(row)
                    else:
                        logging.info(f"Row {idx} Skipped because of non-valid data, added to rejected.csv\n")
                        nonValidRows.append(row)

            self.writeRejectFile(nonValidRows)

            return total_rows,len(validRows),len(nonValidRows),validRows
        except Exception as e:
            logging.error(f"Failed to read deliveries from '{self.file_path}': {e}")
            sys.exit(f"Run ended because there is no {self.file_path}, or it failed to read deliveries from {self.file_path}")
            # Return empty list to ensure callers always get an iterable
            #return 0,0,0,[]


    def isFloat(self,string):
        if isinstance(self.stringToNumber(string), float):
            return True
        else:
            return False

    def stringToNumber(self,string):
        try:
            # convert a numeric string to a int or float
            num = ast.literal_eval(string) # https://www.geeksforgeeks.org/python/convert-string-to-float-in-python/
            if type(num) == int:
                num = float(num)
            return num
        except:
            logging.warning(f"'{string}', is not a numeric string")

    def validCustomer(self, customer):
        # check if customer is not-empty and that it is printable
        regPattern = re.compile(r"^[a-åA-Å]+$") # complie the regEx pattern

        if len(customer) != 0 and re.fullmatch(regPattern, customer): # https://www.geeksforgeeks.org/python/how-to-check-a-valid-regex-string-using-python/
            return True
        else:
            logging.warning(f"{customer} is either empty or contains non-printable characters")
            return False

    def validLatLong(self,lat,long):
            # check of the latitude and longditude is within the range
            if (-90 <= lat <= 90) and (-180 <= long <= 180):
                return True
            else:
                logging.warning(f"{lat} and/or {long} is not within the range of lat(-90 to 90) or long(-180 to 180)")
                return False

    def validWeight(self,weight):
         # check of the weight is non-negative
            if weight >= 0:
                return True
            else:
                logging.warning(f"{weight}, weight can not be a negative number")
                return False

    def validPriority(self,priority):
        match priority:
            case 'low' | 'medium' | 'high':  # Matches Low, Medium, High # https://www.geeksforgeeks.org/python/python-match-case-statement/
                return True
            case _:
                logging.warning(f"'{priority}', does not match one of the pre-defined priority categories(low | medium | high)")
                return False

    def writeRejectFile(self,list): # https://www.geeksforgeeks.org/python/working-csv-files-python/
        # name of fields
        fields = ['customer', 'latitude', 'longitude', 'priority', 'weight_kg']
        # csv-filename
        fileName = 'rejected.csv'

        # writing to csv file
        with open(fileName, 'w') as csvfile:
            # creating a csv dict writer object
            writer = csv.DictWriter(csvfile, fieldnames=fields)
            # writing headers (field names)
            writer.writeheader()
            # writing data rows
            writer.writerows(list)