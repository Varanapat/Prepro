"""calculate the ages"""
def ages():
    """solving"""
    birth = {"date":int(input()), "mon":int(input()), "yrs":int(input())}
    today = {"datet":int(input()), "mont":int(input()), "yrst":int(input())}
    yrs = today.get("yrst") - birth.get("yrs")
    mon = today.get("mont") - birth.get("mon")
    date = today.get("datet") - birth.get("date")
    if mon < 0 or (mon == 0 and date < 0):
        print(yrs - 1)
    elif yrs < 0:
        print("Error")
    else:
        print(yrs)
ages()
