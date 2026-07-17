"""This is function"""
def function(x,y):
    """find the answer"""
    a = 9 * y + 5 + 2 * x
    b = 12 * y + 5 + 5 * x
    return ((6 * a + 14) - (12 * y + 14)) * b
result= function(float(input()),float(input()))
print(f"{result:.2f}")
