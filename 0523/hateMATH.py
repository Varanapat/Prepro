"""I HATE math"""
import math
def hatem():
    """This function helps Ptee find the answer"""
    x = int(input())
    y = int(input())
    a = 3 * (math.log(x,2))
    b = math.cos(math.radians(x ** 2 + y))
    c = math.sqrt(x + y)
    print(round(((a + b) / c) + math.factorial(y),2))
hatem()
