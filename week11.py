

data = [
    {"city": "Hyd", "weight": 500},
    {"city": "Hyd", "weight": 300},
    {"city": "Chennai", "weight": 200}
]

# Calculate total weight per city
result = {}

for d in data:
    city = d["city"]
    weight = d["weight"]

    if city in result:
        result[city] += weight
    else:
        result[city] = weight

print("\nTotal weight by city:")
for city in result:
    print(city, ":", result[city])