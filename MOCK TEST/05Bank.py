"""This is Bank"""
def mon():
    """THIS IS DOCSTRING"""
    bank = float(input())
    own_money = float(input())
    error = 0
    while True:
        a = input()
        if a == "end":
            break
        process = a[0]
        amount = float(a[2:])
        if process == "D":
            own_money,bank,error = dor_d(own_money,amount,bank,error)
        elif process == "W":
            own_money,bank,error = wor_w(own_money,amount,bank,error)
        else:
            error += 1
    
        if error == 3:
            break
    print(f"{bank:.2f}")
    print(f"{own_money:.2f}")

def dor_d(own_money,amount,bank,error):
    """For_d"""
    if own_money - amount >= 0:
        own_money = own_money - amount
        bank = bank + amount
        if error > 0:
            error = 0
    else:
        error += 1
    return own_money,bank,error

def wor_w(own_money,amount,bank,error):
    """for w"""
    if bank - amount >= 0:
        bank = bank - amount
        own_money = own_money + amount
        if error > 0:
            error = 0
    else:
        error += 1
    return own_money,bank,error
mon()