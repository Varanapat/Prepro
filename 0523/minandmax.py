"""find min and max number"""
def minmax():
    """Tis function helps find min and max number"""
    num1 = int(input())
    num2 = int(input())
    num3 = int(input())
    num4 = int(input())
    num5 = int(input())
    print("Most: ", max(num1, num2, num3, num4, num5), ",", sep = "", end = " ")
    print("Least:", min(num1, num2, num3, num4, num5))
minmax()
