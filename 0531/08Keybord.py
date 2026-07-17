"""This is Keyboard"""
import math as m
def dis(word):
    """Find the distance"""
    row1 = "QWERTYUIOP"
    row2 = "ASDFGHJKL'"
    row3 = "ZXCVBNM,./"
    x1 = 0
    y1 = 0
    round = 0
    ans = 0
    for i in word:
        if i in row1:
            y1 = 2
            x1 = row1.index(i)
        elif i in row2:
            y1 = 1
            x1 = row2.index(i)
        elif i in row3:
            y1 = 0
            x1 = row3.index(i)
        if not round:
            x2,y2 = x1,y1
            round += 1
        else:
            ans += m.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            x2,y2 = x1,y1
    print(f"{ans:.4f}")
dis(input())
