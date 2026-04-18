def hotel_cost(days):
    return 140 * days
def planeRide_cost(city):
    if "kolkata" == city:
        return 183
    elif "dallas" == city:
        return 220
    elif "Islamabad" == city:
        return 222
    elif "islanpur" == city:
        return 475
def car_cost(days):
    if days >= 7:
        return 40 * days - 50
    elif days >= 3:
        return 40 * days - 20
    else:
        return 40 * days
def trip_cost(city,days,spending_money):
    return car_cost(days)+hotel_cost(days)+planeRide_cost(city)+spending_money
print("Cost of car rental: ",car_cost(5))

print("Cost of plane ride: ",planeRide_cost("Islamabad"))

print("Cost of hotel room: ", hotel_cost(7))

print("Total cost of the trip:",trip_cost("Islamabad",7,500))

print(trip_cost("Islamabad",6,500))