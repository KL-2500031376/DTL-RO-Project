# WEEK 5 - Shipment and Vehicle Management

shipments = []
vehicles = []

distance_map = {
    ("Vijayawada","Hyderabad"):280,
    ("Hyderabad","Chennai"):630,
    ("Chennai","Bangalore"):350
}

rate = 0.05

def calculate_cost(source,destination,weight):
    distance = distance_map.get((source,destination))
    if distance is None:
        return None,None
    cost = distance * weight * rate
    return distance,cost


def add_shipment():
    sid = input("Shipment ID: ")
    src = input("Source: ")
    dest = input("Destination: ")
    weight = float(input("Weight (kg): "))

    distance,cost = calculate_cost(src,dest,weight)

    shipment = {
        "id":sid,
        "source":src,
        "destination":dest,
        "weight":weight,
        "distance":distance,
        "cost":cost,
        "vehicle":None
    }

    shipments.append(shipment)
    print("Shipment added")


def add_vehicle():
    vid = input("Vehicle ID: ")
    cap = float(input("Capacity (kg): "))

    vehicle = {
        "id":vid,
        "capacity":cap,
        "available":True
    }

    vehicles.append(vehicle)
    print("Vehicle added")


def assign_vehicle():
    sid = input("Shipment ID: ")

    for s in shipments:
        if s["id"] == sid:
            for v in vehicles:
                if v["available"] and v["capacity"] >= s["weight"]:
                    s["vehicle"] = v["id"]
                    v["available"] = False
                    print("Vehicle assigned")
                    return
    print("No vehicle available")


def view_shipments():
    for s in shipments:
        print(s)


while True:
    print("\n1 Add Shipment")
    print("2 Add Vehicle")
    print("3 Assign Vehicle")
    print("4 View Shipments")
    print("5 Exit")

    ch = input("Choice: ")

    if ch=="1":
        add_shipment()
    elif ch=="2":
        add_vehicle()
    elif ch=="3":
        assign_vehicle()
    elif ch=="4":
        view_shipments()
    elif ch=="5":
        break