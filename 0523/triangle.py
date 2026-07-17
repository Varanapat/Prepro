"""calculate the triangle & find the missing side"""
import math
def sidetri():
    """if there is a triangle, will find the mising side"""
    a = float(input())
    b = float(input())
    angle = float(input())
    if angle < 180:
        missing = math.sqrt(a ** 2 + b ** 2 - 2 * a * b * math.cos(math.radians(angle)))
        area = 0.5 * a * b * math.sin(math.radians(angle))
        print(f"{missing:.2f}")
        print(f"{area:.2f}")
    else:
        print("Not a Triangle")
sidetri()
