"""My summer car"""
def car(x, y):
    """calculate the fuel"""
    if x <= 5:
        x = x * 5 - y
        if x >= 0:
            print("You have enough fuel to get to Teimo's shop.")
        else:
            print("You do not have enough fuel to get to Teimo's shop.")
    else:
        print("Impossible!!!")
car(float(input()), float(input()))
