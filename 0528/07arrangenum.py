"""This is arrange the number"""
def more(x,y):
    """Find the more"""
    if x > y:
        return x
    return y
def less(x,y):
    """Find less"""
    if x > y:
        return y
    return x
def mid(x,y,z):
    """Find mid"""
    if x > y > z:
        return y
    if z > y > x:
        return y
    if x > z > y:
        return z
    if y > z > x:
        return z
    return x
def real_num():
    """Find the third from the lowest"""
    numa = int(input())
    numb = int(input())
    numc = int(input())
    low3 = more(more(numa,numb),numc)
    low1 = less(less(numa,numb),numc)
    low2 = mid(numa,numb,numc)
    while True:
        kuay = input()
        if kuay == "End":
            break
        number = int(kuay)
        if number < low1:
            low3,low2,low1 = low2,low1,number
        elif number < low2:
            low3,low2 = low2,number
        elif number < low3:
            low3 = number
    print(f"The Third is {low3}")
real_num()

