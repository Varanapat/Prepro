"""Function for Number Factory"""
def final(a):
    """Final function"""
    num = measure(a)
    j = 0
    b = a
    for i in range(num):
        a = int(a)
        for abc in range(num,j,-1):
            a = a % (10) ** abc
        a = a // 10 ** i
        if not a:
            pass
        else:
            print(a * 10 ** i)
        a = b
        j = j + 1
def measure(a):
    """Find the len"""
    num_digits = 0
    digit = a
    while digit:
        digit //= 10
        num_digits += 1
    return num_digits
final(int(input()))