"""KUAY"""
def mienn(xi,yi):
    """FINDING MIN NUMBERS"""
    if xi < yi:
        n = xi
    else:
        n = yi
    return n
def mada(xa,ya):
    """FINDING MAX NUMBERS"""
    if xa > ya:
        m = xa
    else:
        m = ya
    return m
def midmadnum (a,b,c,d,e):
    """FINDING MIN AND MAX NUM"""
    mitnfnum = mienn(mienn(mienn(a,b),mienn(c,d)),e)
    masxfnum = mada(mada(mada(a,b),mada(c,d)),e)
    print(f"Most: {int(masxfnum)}, Least: {int(mitnfnum)}")
midmadnum(int(input()),int(input()),int(input()),int(input()),int(input()))