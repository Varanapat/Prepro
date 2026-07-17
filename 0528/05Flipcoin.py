"""Flip Coin"""
def coin():
    """flip the coin"""
    h = 0
    h1 = 0
    t = 0
    while True:
        coin = input().capitalize()
        if coin == "Stop":
            break
        if coin == "H":
            h += 1
            if h > h1:
                h1 = h
        if coin == "T":
            t += 1
            h = 0
    print(h1)
coin()