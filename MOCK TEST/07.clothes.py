"""ABCDE"""
def clothes():
    """A"""
    hour = int(input())
    status = input().upper()
    wet = 8.00
    lost = 0
    for i in status:
        if i in ("C","N","W"):
            wet = for_normal(i,wet,hour)
        elif i in ("R","S"):
            wet = for_rainny(i,wet)
        else:
            lost += 1

        if wet == 0.00 or lost == 1:
            break
        hour += 1
        if hour == 24:
            hour = 0
    if wet == 0.00:
        print("Dry")
    elif lost == 1:
        print("Lost")
    else:
        print(f"Still Wet (Wet Level: {wet:.2f})")

def for_normal(i,wet,hour):
    """Normal weather"""
    if 6 <= hour < 18:
        if i == "C":
            wet -= 0.50
        elif i == "N":
            wet -= 1.00
        else:
            wet -= 1.50
    else:
        if i == "C":
            wet -= 0.25
        elif i == "N":
            wet -= 0.50
        else:
            wet -= 0.75
    return wet

def for_rainny(i,wet):
    """For rainny seasons"""
    if i == "R":
        wet += 2.00
    else:
        wet += 3.00
    if wet > 16.00:
        wet = 16.00
    return wet

clothes()