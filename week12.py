

cities = ["Hyd", "Chennai", "Bangalore"]
weights = [800, 200, 400]

print("\nShipment Weight Visualization:\n")

for i in range(len(cities)):
    print(cities[i], ":", "*" * (weights[i] // 50))