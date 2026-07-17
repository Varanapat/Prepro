"""lol rank"""
def ranklol():
    """rank lol"""
    rank = input()
    a = "Iron"
    b = "Bronze"
    c = "Silver"
    d = "Gold"
    e = "Platinum"
    f = "Emerald"
    g = "Diamond"
    h = "Master"
    i = "Grandmaster"
    j = "Challenger"
    if rank in (a, b, c, d, e, f, g, h, i, j):
        if rank in (a, b):
            print(a + " " + b)
        elif rank == c:
            print(a + " " + b + " " + c + " " + d)
        elif rank == d:
            print(c + " " + d + " " + e)
        elif rank == e:
            print(d + " " + e + " " + f)
        elif rank == f:
            print(e + " " + f + " " + g)
        elif rank == g:
            print(f + " " + g)
        elif rank in (h, i, j):
            print("Solo Only!!")
    else:
        print("Error please enter your rank again!")
ranklol()
