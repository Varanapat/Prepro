"""help ypu find the number of duck and bunny"""
def duckbun():
    """solving"""
    a = int(input())
    b = int(input())
    x = (b - 2 * a) / 2
    if x % 1 == 0 and x >= 0 and a - x >= 0:
        x = int(x)
        y = a - x
        print(x)
        print(y)
    else:
        print("ERROR")
duckbun()

