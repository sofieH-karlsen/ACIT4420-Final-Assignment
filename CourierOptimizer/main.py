from modules.validateDelivery import DeliveryValidator
from modules.calculateDistance import calcDistance

one = DeliveryValidator().validDeliveries
a = one[0]['latitude']
b = one[0]['longitude']

c = one[1]['latitude']
d = one[1]['longitude']

test = round(calcDistance(a,b,c,d),2) # Rounding it to 2 decimals for readability

print(a,b)
print(c,d)

print(test, "km")