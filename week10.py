import math

cities = {
    "A": (0, 0),
    "B": (3, 4),
    "C": (6, 8)
}

def distance(c1, c2):
    x1, y1 = cities[c1]
    x2, y2 = cities[c2]
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print("Distance A-B:", distance("A", "B"))
print("Distance B-C:", distance("B", "C"))