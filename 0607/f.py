"""Funcion"""
def f(x):
    return 3 * x + 5

def g(x):
    return (f(4 * x) + 23) / 2

def ho(x,y):
    return f"{(g(f(3 * y) + 2 * x) - g(2 * y)) * (f(4 * y) + 5 * x):.2f}"

ho(float(input()),float(input()))
