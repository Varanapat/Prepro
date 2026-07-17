"""this is ELECTRICAL BILL"""
def bill(a):
    """FOR TV"""
    return 3 * a / 1000 * 30

def bill2(b):
    """FOE MICROWAVE"""
    return 1 * b / 1000 * 30

def bill3(c):
    """FOE HAIR DRYER"""
    return 0.5 * c / 1000 * 30

def bill4(d):
    """FOR LIGHT"""
    return (5 * d / 1000 * 30) * 4

def bill5(e):
    """FOR REFRIGERATOR"""
    return 24 * e / 1000 * 30

def electrical(a,b,c,d,e):
    """for all the bills"""
    TV = bill(a)
    print(f"TV {a} Watt 1 ea for 3 hours")
    print(f"{TV:.2f} unit.")
    Micro = bill2(b)
    print(f"Microwave {b} Watt 1 ea for 1 hours")
    print(f"{Micro:.2f} unit.")
    Hair = bill3(c)
    print(f"Hair dryer {c} Watt 1 ea for 0.5 hours")
    print(f"{Hair:.2f} unit.")
    Light = bill4(d)
    print(f"Light bulb {d} Watt 4 ea for 5 hours")
    print(f"{Light:.2f} unit.")
    ref = bill5(e)
    print(f"Refrigerator {e} Watt 1 ea for 24 hours")
    print(f"{ref:.2f} unit.")

electrical(int(input()),int(input()),int(input()),int(input()),int(input()))
