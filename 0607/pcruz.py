"""Valo"""
import math as m
def main():
    """Main part"""
    cruzx = float(input())
    cruzy = float(input())
    n = 0
    for i in range(4):
        x = float(input())
        y = float(input())
        if tele_mate(cruzx,cruzy,x,y) <= 35:
            n += 1
    if n > 0:
        print(f"I can use Swift Step to {n} allies.")
    else:
        print("Oh no! This position is bad...")

def tele_mate(x,y,x1,y1):
    """Checked the distance"""
    dis = m.sqrt((x1 - x)** 2 + (y1 - y)** 2)
    return dis

main()
