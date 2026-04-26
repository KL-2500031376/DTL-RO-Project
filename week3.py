# WEEK 3 - Cost Estimation System

shipments = []

# Predefined distances (in km)
distance_map = {
    ("Vijayawada", "Hyderabad"): 280,
    ("Hyderabad", "Chennai"): 630,
    ("Chennai", "Bangalore"): 350,
    ("Vijayawada", "Chennai"): 450
}

rate_per_km_per_kg = 0.05  # cost rate

while True:
    print("\n1. Add Shipment")
    print("2. View Shipments with Cost")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        shipment_id = input("Enter Shipment ID: ")
        source = input("Enter Source City: ")
        destination = input("Enter Destination City: ")
        weight = float(input("Enter Weight (kg): "))
        priority = input("Enter Priority (High/Medium/Low): ")

        distance = distance_map.get((source, destination))

        if distance is None:
            print("Route not available in system.")
            continue

        cost = distance * weight * rate_per_km_per_kg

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
        print("Shipment added with cost calculated!")

    elif choice == "2":
        if not shipments:
            print("No shipments available.")
        else:
            print("\n--- Shipment Details ---")
            for s in shipments:
                print(f"{s['id']} | {s['source']} -> {s['destination']} | "
                      f"{s['weight']} kg | {s['distance']} km | Cost: ₹{s['cost']:.2f}")

    elif choice == "3":
        print("Exiting system...")
        break

    else:
        print("Invalid choice!")