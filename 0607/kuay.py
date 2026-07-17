"""KUAY"""
def main():
    number = int(input())
    for i in range(number):
        for _ in range(number - i -1):
            print(" " * (number - i -1),end ="")
        for _ in range(2 * i + 1):
            print(f"{number}",end = "")
        print()


def tawan():
    n = int(input())
    for i in range(n):
        print("   " * (n - i - 1), end="")
        for j in range(n, n - i - 1, -1):
            print(f"{j:02d} ", end="")