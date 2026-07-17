"""About Grades"""
def grades(gg):
    """ABS"""
    if gg > 100 or gg < 0:
        print("ERR")
    else:
        if gg >= 95:
            print("A")
        elif gg >= 90:
            print("B+")
        elif gg >= 85:
            print("B")
        elif gg >= 80:
            print("C+")
        elif gg >= 75:
            print("C")
        elif gg >= 70:
            print("D+")
        elif gg >= 65:
            print("D")
        elif gg >= 60:
            print("F+")
        else:
            print("F")

grades(float(input()))
