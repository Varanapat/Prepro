"""This is calculating the average"""
def average():
    """AVERAGE"""
    i = 0
    num1 = 0
    while i < 10:
        num = int(input())
        num1 += num
        i += 1
    num1 /= 10
    print(f"Average is {num1}")
average()