# WEEK 7 - Inheritance Transport System

class Record:

    def __init__(self,id):
        self.id = id

    def show_id(self):
        print("Record ID:",self.id)


class Shipment(Record):

    def __init__(self,id,source,destination,weight):
        super().__init__(id)
        self.source = source
        self.destination = destination
        self.weight = weight
        self.vehicle = None

    def display(self):
        print(self.id,self.source,self.destination,self.weight,self.vehicle)


class Vehicle(Record):

    def __init__(self,id,capacity):
        super().__init__(id)
        self.capacity = capacity
        self.available = True


shipments = []
vehicles = []


def add_shipment():
    sid = input("Shipment ID: ")
    src = input("Source: ")
    dest = input("Destination: ")
    w = float(input("Weight: "))

    shipments.append(Shipment(sid,src,dest,w))


def add_vehicle():
    vid = input("Vehicle ID: ")
    cap = float(input("Capacity: "))

    vehicles.append(Vehicle(vid,cap))


def assign():
    sid = input("Shipment ID: ")

    for s in shipments:
        if s.id == sid:
            for v in vehicles:
                if v.available and v.capacity >= s.weight:
                    s.vehicle = v.id
                    v.available = False
                    print("Vehicle Assigned")
                    return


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
        assign()
    elif ch=="4":
        view()
    elif ch=="5":
        break