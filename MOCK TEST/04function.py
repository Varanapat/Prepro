"""This is function"""
import math as m
def maths():
    """FUNCTION"""
    x = float(input())
    y = float(input())
    z = float(input())
    print(f"{func_h(x,y,z):.3f}")
    print(f"{func_g(x,y):.3f}")
    print(f"{func_f(x):.3f}")
def func_f(x):
    """F"""
    fx = 7 * x ** 2 + 3 * x + 11
    return fx

def func_g(x,y):
    """G"""
    gx = (m.sqrt(3 * func_f(x))) / (4 * y) - 5 * x * y
    return gx

def func_h(x,y,z):
    """H"""
    hx = func_g(func_f(z ** 2) + x ** y,func_g(x * y,func_f(func_g(y,m.sqrt(z ** 5)))))
    hx = hx / (2 * x * m.sqrt(z * y ** 2) + 91)
    hx = hx + (7 * x * y / (13 * z)) + 6
    return hx

maths()
