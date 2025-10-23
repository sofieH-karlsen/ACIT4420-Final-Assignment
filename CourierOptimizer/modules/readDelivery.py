import csv

filename = 'deliveries.csv'

# Open the CSV file
with open(filename, mode='r') as csvfile:
    # create a csv reader object from the file object
    csvreader = csv.DictReader(csvfile)
    # Convert to a list of dictionaries
    data = [row for row in csvreader]

print(data)
for delivery in data:
    print(f"Customer: {delivery['customer']}")