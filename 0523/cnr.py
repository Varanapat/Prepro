"""Find the CNR"""
import math
def cnr():
    """function helps u find the CNR"""
    book = int(input())
    pick = int(input())
    x = math.factorial(book)
    y = math.factorial(pick) * math.factorial(book - pick)
    print(int(x / y))
cnr()
