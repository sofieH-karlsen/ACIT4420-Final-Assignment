import csv
import ast

class DeliveryValidator:
    """ Class read and validate the CSV data"""
    def __init__(self, file_path="deliveries.csv"):
        self.file_path = file_path
        self.validDeliveries = self.validDeliveries()

    def validDeliveries(self):
        with open('deliveries.csv', mode='r') as file:
            csv_reader = csv.DictReader(file)  # Create DictReader
            validRows = []  # List to store dictionaries
            nonValidRows = [] # List to store the rows with non-valid data
            for row in csv_reader:
                if (self.isFloat(row['latitude'])) and (self.isFloat(row['longitude'])) and (self.isFloat(row['weight_kg'])):
                    row['latitude'] = self.stringToNumber(row['latitude'])
                    row['longitude'] = self.stringToNumber(row['longitude'])
                    row['weight_kg'] = self.stringToNumber(row['weight_kg'])

                    if (self.validCustomer(row['customer'])) and (self.validLatLong(row['latitude'],row['longitude'])) and (self.validPriority(row['priority'])):
                        validRows.append(row)
                    else:
                        print(f"{row}, \nRow contains non-valid data\n")
                        nonValidRows.append(row)
                else:
                    print(f"{row}, \nRow contains non-valid data\n")
                    nonValidRows.append(row)

        print('Valid Rows')
        for data in validRows:
            print(data)
        print('---')
        print('non-valid Rows')
        for i in nonValidRows:
            print(i)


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
            print(f"{string}, is not a numeric string")

    def validCustomer(self, customer):
        # check if customer is not-empty and that it is printable
        if len(customer) != 0 and customer.isprintable(): # https://www.w3schools.com/python/ref_string_isprintable.asp
            return True
        else:
            print("given 'customer' is either empty or contains non-printable characters")
            return False

    def validLatLong(self,lat,long):
            # check of the latitude and longditude is within the range
            if (-90 <= lat <= 90) and (-180 <= long <= 180):
                return True
            else:
                print(f"{lat} and/or {long} is not within the range")
                return False

    def validPriority(self,priority):
        match priority:
            case 'low' | 'medium' | 'high':  # Matches Low, Medium, High # https://www.geeksforgeeks.org/python/python-match-case-statement/
                return True
            case _:
                print(f"{priority}, does not match one of the pre-defined priority categories")
                return False

one = DeliveryValidator()
