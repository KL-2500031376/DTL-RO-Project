# WEEK 2 - Menu Driven Shipment System

shipments = []

while True:
    print("\n1. Add Shipment")
    print("2. View Shipments")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        shipment_id = input("Enter Shipment ID: ")
        source = input("Enter Source City: ")
        destination = input("Enter Destination City: ")
        weight = float(input("Enter Weight (kg): "))
        priority = input("Enter Priority (High/Medium/Low): ")

        shipment = {
            "id": shipment_id,
            "source": source,
            "destination": destination,
            "weight": weight,
            "priority": priority
        }

        shipments.append(shipment)
        print("Shipment added successfully!")

    elif choice == "2":
        if len(shipments) == 0:
            print("No shipments available.")
        else:
            print("\n--- All Shipments ---")
            for s in shipments:
                print(f"{s['id']} | {s['source']} -> {s['destination']} | {s['weight']} kg | {s['priority']}")

    elif choice == "3":
        print("Exiting system...")
        break

    else:
        print("Invalid choice!")