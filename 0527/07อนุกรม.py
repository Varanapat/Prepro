"""Arithmetic progression Building"""
def for_d (value,start,n):
    """D method"""
    for i in range(n):
        if not i:
            print(f"[ {start} ]", end = "")
        else:
            a = i * value + start
            print(f"[ {a} ]",end = "")
def for_r(value,start,n):
    """R method"""
    result = start
    for i in range(n):
        if not i:
            print(f"[ {result} ]",end = "")
        else:
            result = value * result
            print(f"[ {result} ]",end = "")
def sel(choose,value,start,n):
    """selection method"""
    if choose == "d":
        for_d (value,start,n)
    else:
        for_r (value,start,n)
sel(input().lower(),int(input()),int(input()),int(input()))