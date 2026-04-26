class InvalidWeightError(Exception):
    pass


def validate_weight(w):
    if w <= 0:
        raise InvalidWeightError("Weight must be positive")


def add_shipment():
    try:
        w = float(input("Enter weight: "))
        validate_weight(w)
        print("Valid weight:",w)
    except InvalidWeightError as e:
        print(e)
    except:
        print("Invalid input")


while True:
    print("\n1 Add Shipment\n2 Exit")
    ch = input("Choice:")

    if ch=="1":
        add_shipment()
    elif ch=="2":
        break