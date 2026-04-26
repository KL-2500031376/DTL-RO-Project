import json

class Shipment:
    def __init__(self,id,source,destination,weight):
        self.id = id
        self.source = source
        self.destination = destination
        self.weight = weight

    def to_dict(self):
        return self.__dict__


shipments = []


def save_data():
    with open("shipments.json","w") as f:
        json.dump([s.to_dict() for s in shipments],f)


def load_data():
    global shipments
    try:
        with open("shipments.json","r") as f:
            data = json.load(f)
            shipments = [Shipment(**d) for d in data]
    except:
        shipments = []


def add():
    id = input("ID: ")
    src = input("Source: ")
    dest = input("Destination: ")
    w = float(input("Weight: "))

    shipments.append(Shipment(id,src,dest,w))
    save_data()


def view():
    for s in shipments:
        print(s.id,s.source,s.destination,s.weight)


load_data()

while True:
    print("\n1 Add\n2 View\n3 Exit")
    ch = input("Choice:")

    if ch=="1":
        add()
    elif ch=="2":
        view()
    elif ch=="3":
        break