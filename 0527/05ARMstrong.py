"""Arm strong Number"""
def main(a):
    """find the arm strong number"""
    for i in range(10,2,-1):
        print(i)
def tens(a):
    num = len(a)
    a = int(a)
    for i in range(num,1,-1):
        a = a % (10) ** i
    a = a // 10 ** 1
    print(a)        
# the above one is not use for now. Just write maybe i will use it 
"""Function for Number Factory"""
def measure(a):
    """Find the len"""
    num_digits = 0
    digit = a
    while digit:
        digit //= 10
        num_digits += 1
    return num_digits
def final(a):
    """Final function"""
    num = measure(a)
    j = 0
    original = a
    c = 0
    for i in range(num):
        a = int(a)
        for abc in range(num,j,-1):
            a = a % (10) ** abc
        a = a // 10 ** i
        if not a:
            pass
        else:
            c = c + a  ** num
        a = original
        j = j + 1
    if c != original:
        print(f"{original} is not a ArmStrong number")
    elif c == original:
        print(f"{original} is a ArmStrong number")
final(int(input()))

