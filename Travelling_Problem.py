def vehicle_name(vehicle):
    if vehicle == 1:
        return "Bike"
    elif vehicle == 2:
        return "Car"
    elif vehicle == 3:
         return "Bus"

def fare(vehicle,distance):
    if vehicle == 1:
        if 0< distance <= 50:
            amount = 5
        elif distance <= 200:
            amount = 4 
        elif distance > 200:
            amount = 3.5
    elif vehicle == 2:
        if 0< distance <= 50:
            amount = 10
        elif distance <= 200:
            amount = 9
        elif distance > 200:
            amount = 8
    elif vehicle == 3:
        if 0< distance <= 50:
            amount = 8
        elif distance <= 200:
            amount = 7
        elif distance > 200:
            amount = 6 
    total_amount = amount * distance
    return total_amount

name = input("Enter Passenger Name : ")
distance = float(input("Enter Distance (km) : "))
vehicle = int(input("Enter Vehicle Type (1 for Bike, 2 for Car, 3 for Bus ) : "))
print()
print(f"Passenger Name : {name}")
print(f"Vehicle Type : {vehicle_name(vehicle)}")
print(f"Distance : {distance}")
print(f"Base Fare : ₹{fare(vehicle,distance)}")
if fare(vehicle,distance) > 1500 :
    discount = fare(vehicle,distance) * 0.05
else:
    discount = 0
if discount > 0:
    print(f"Discount (5%) : ₹{discount}")
print(f"Total Amount Payable : ₹{fare(vehicle,distance) - discount}")
if distance > 500 :
    print("Suggestion : It's better to travel by train or flight for long distances. ")
    
