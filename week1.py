# WEEK 1 - Basic Shipment Entry

shipment_id = input("Enter Shipment ID: ")
source = input("Enter Source City: ")
destination = input("Enter Destination City: ")
weight = float(input("Enter Weight (kg): "))
priority = input("Enter Delivery Priority (High/Medium/Low): ")

print("\n--- Shipment Summary ---")
print(f"Shipment ID : {shipment_id}")
print(f"From        : {source}")
print(f"To          : {destination}")
print(f"Weight      : {weight} kg")
print(f"Priority    : {priority}")