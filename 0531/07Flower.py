"""This is flower s shop"""
def flo(flower_name):
    """Wonder if the flower s shop have the flower or not"""
    have = 0
    flower_ss = ""
    no_flower = ""
    price = 0
    for i in flower_name:
        match i:
            case "A":
                flower_ss += "Azalea"
                have += 1
                price += 125
            case "C":
                flower_ss += "Camellia"
                have += 1
                price += 200
            case "D":
                flower_ss += "Daisy"
                have += 1
                price += 50
            case "E":
                flower_ss += "Everlasting"
                have += 1
                price += 230
            case "H":
                flower_ss += "Hazel"
                have += 1
                price += 400
            case "I":
                flower_ss += "Ivy"
                have += 1
                price += 85
            case "K":
                flower_ss += "Kosumosu"
                have += 1
                price += 50
            case "L":
                flower_ss += "Lily"
                have += 1
                price += 45
            case "M":
                flower_ss += "Marigold"
                have += 1
                price += 110
            case "P":
                flower_ss += "Parsley"
                have += 1
                price += 65
            case "R":
                flower_ss += "Rosemary"
                have += 1
                price += 90
            case "S":
                flower_ss += "Sage"
                have += 1
                price += 340
            case "T":
                flower_ss += "Thyme"
                have += 1
                price += 235
            case "V":
                flower_ss += "Violet"
                have += 1
                price += 500
            case _:
                if i not in no_flower:
                    have -= 1
                    no_flower += i + " "
    if have == len(flower_name):
        print(f"Your orders: {flower_ss.strip()}")
        print(f"Totals: {price} baht")
    else:
        print("Sorry, We don't have the flower you want.")
        print(f"Flowers in your orders that we don't have: {no_flower.strip()}")
flo(input().upper())

