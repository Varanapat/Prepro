"""calculate the ages"""
def ages():
    """solving"""
    birth = {"date":int(input()), "mon":int(input()), "yrs":int(input())}
    today = {"datet":int(input()), "mont":int(input()), "yrst":int(input())}
    yrs = today.get("yrst") - birth.get("yrs")
    mon = today.get("mont") - birth.get("mon")
    date = today.get("datet") - birth.get("date")
    if yrs == 0:
        if mon == 0:
            if date >= 0:
                print("0")
            else:
                print("Error")
        elif mon > 0:
            print("0")
        else:
            print("Error")
    elif yrs > 0:
        if mon < 0 or (mon == 0 and date < 0):
            print(yrs - 1)
        else:
            print(yrs)
    else:
        print("Error")
ages()
