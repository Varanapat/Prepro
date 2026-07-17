"""mining title"""
import math as m
def main():
    h = float(input())
    d = float(input())
    i = 0
    while i < 3 and h > 0:
        action = input()
        if action == "Mining":
            da =  mining(d,h)
            h -= da
            print(f"Use Mining deal {da} damage.")
        elif action == "Special":
            da = Special(d,h)
            h -= da
            print(f"Use Special Attack deal {da} damage.")
        elif action == "TNT":
            da = TNT(d,h)
            h -= da
            print(f"Use TNT deal {da} damage.")
        else:
            print("We don't know that skill.")
        print(out_u)
        i += 1

def out_u(h):
    """checking when its less than 0 or not"""
    if h > 0:
        x = f"Ore's health is {h:.2f}. We need to dig in more."
    else:
        x =f"Ore's health is down to {h:.2f}. We Succesfully mined the ore."
    return x

def mining(d,h):
    """For mining"""
    da = m.ceil(d * (d / h) * 2)
    return da

def Special(d,h):
    """For special attack"""
    da = m.floor((mining(d,h) + 10) * 3)
    return da

def TNT(d,h):
    """For TNT"""
    da = m.floor((h / 3) * mining(d,h))
    return da

main()