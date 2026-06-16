# List and Tuple 


cities = [
    "Delhi",
    "Mumbai",
    "Chennai",
    "Kolkata",
    "Pune",
    "Jaipur",
    "Lucknow",
    "Hyderabad"
]

print("First 4 cities:", cities[:4])
print("Last 4 cities:", cities[-4:])

cities.append("Bangalore")
print("After adding city:", cities)

cities.pop(0)
print("After removing first city:", cities)

city_tuple = tuple(cities)
print("Tuple:", city_tuple)