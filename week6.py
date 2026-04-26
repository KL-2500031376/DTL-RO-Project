# WEEK 6 - OOP Transport System

class Shipment:

    def __init__(self,sid,source,destination,weight):
        self.sid = sid
        self.source = source
        self.destination = destination
        self.weight = weight
        self.vehicle = None

    def display(self):
        print(self.sid,self.source,self.destination,self.weight,self.vehicle)


class Vehicle:

    def __init__(self,vid,capacity):
        self.vid = vid
        self.capacity = capacity
        self.available = True


shipments = []
vehicles = []


def add_shipment():
    sid = input("Shipment ID: ")
    src = input("Source: ")
    dest = input("Destination: ")
    w = float(input("Weight: "))

    s = Shipment(sid,src,dest,w)
    shipments.append(s)
    print("Shipment added")


def add_vehicle():
    vid = input("Vehicle ID: ")
    cap = float(input("Capacity: "))

    v = Vehicle(vid,cap)
    vehicles.append(v)
    print("Vehicle added")


def assign_vehicle():
    sid = input("Shipment ID: ")

    for s in shipments:
        if s.sid == sid:
            for v in vehicles:
                if v.available and v.capacity >= s.weight:
                    s.vehicle = v.vid
                    v.available = False
                    print("Vehicle assigned")
                    return
    print("No vehicle available")


def view():
    for s in shipments:
        s.display()


while True:
    print("\n1 Add Shipment")
    print("2 Add Vehicle")
    print("3 Assign Vehicle")
    print("4 View Shipments")
    print("5 Exit")

    ch = input("Choice:")

    if ch=="1":
        add_shipment()
    elif ch=="2":
        add_vehicle()
    elif ch=="3":
        assign_vehicle()
    elif ch=="4":
        view()
    elif ch=="5":
        break