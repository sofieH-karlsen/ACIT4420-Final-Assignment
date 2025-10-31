import csv
import ast

class DeliveryValidator:
    """ Class read and validate the CSV data"""
    def __init__(self, file_path="deliveries.csv"):
        self.file_path = file_path
        self.validDeliveries = self.validDeliveries()
    
    def validDeliveries(self):
        try:
            with open('deliveries.csv', mode='r') as file:
                csv_reader = csv.DictReader(file)  # Create DictReader
                validRows = []  # List to store dictionaries
                for row in csv_reader:
                    print(isNumber(row['longitude']))
                    validRows.append(row)

            for data in validRows:
                print(data)

        except:
            print('hi')


    

    def isNumber(self,string):
        try:
            # convert a numeric string to a int or float
            num = ast.literal_eval(string)
            print(type(num))
            if type(num) == int:
                num = float(num)
            return num
        except:
            print('String can not be converted to int or float')

    def validCustomer(self, customer):
        # check if customer is not-empty and that it is printable
        if len(customer) != 0 and customer.isprintable():
            return True
        else:
            return False

    def validLatLong(self,lat,long):
            # check of the latitude and longditude is within the range
            if (-90 <= lat <= 90) and (-180 <= long <= 180):
                return True
            else:
                return False

    def validPriority(priority):
        match priority:
            case 'Low' | 'Medium' | 'High':  # Matches Low, Medium, High
                return True
            case _:
                return False
