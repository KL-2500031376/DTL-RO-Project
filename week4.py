# WEEK 4 - Modular DTL-RO System

shipments = []

distance_map = {
    ("Vijayawada", "Hyderabad"): 280,
    ("Hyderabad", "Chennai"): 630,
    ("Chennai", "Bangalore"): 350,
    ("Vijayawada", "Chennai"): 450
}

rate_per_km_per_kg = 0.05


def calculate_cost(source, destination, weight):
    distance = distance_map.get((source, destination))
    if distance is None:
        return None, None
    cost = distance * weight * rate_per_km_per_kg
    return distance, cost


def add_shipment():
    shipment_id = input("Enter Shipment ID: ")
    source = input("Enter Source City: ")
    destination = input("Enter Destination City: ")
    weight = float(input("Enter Weight (kg): "))
    priority = input("Enter Priority (High/Medium/Low): ")

    distance, cost = calculate_cost(source, destination, weight)

    if distance is None:
        print("Route not available.")
        return

    shipment = {
        "id": shipment_id,
        "source": source,
        "destination": destination,
        "weight": weight,
        "priority": priority,
        "distance": distance,
        "cost": cost
    }

    shipments.append(shipment)
    print("Shipment added successfully!")


def view_shipments():
    if not shipments:
        print("No shipments available.")
        return

    print("\n--- Shipment Details ---")
    for s in shipments:
        print(f"{s['id']} | {s['source']} -> {s['destination']} | "
              f"{s['weight']} kg | {s['distance']} km | Cost: ₹{s['cost']:.2f}")


def menu():
    while True:
        print("\n1. Add Shipment")
        print("2. View Shipments")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_shipment()
        elif choice == "2":
            view_shipments()
        elif choice == "3":
            print("Exiting system...")
            break
        else:
            print("Invalid choice!")


menu()