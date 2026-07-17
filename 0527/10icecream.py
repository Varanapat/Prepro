"""Make am ice cream"""
def main(number, style):
    """For ice cream cone"""
    for i in range(number):
        for _ in range(number - i -1):
            print(" ",end ="")
        for _ in range(2 * i + 1):
            print(f"{style}",end = "")
        print()
    for i in range(number - 1,0,-1):
        for _ in range(number - i):
            print(" ",end = "")
        for _ in range(2 * i - 1):
            print("_",end = "")
        print()
#main(int(input()),input())
main(int(input()),input())