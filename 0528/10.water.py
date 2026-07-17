"""Drinling water"""
def water():
    """calculating the water"""
    ori_price = int(input())
    cap = int(input())
    pro_price = int(input())
    buy = int(input())
    money = 0
    cap1 = 0
    while buy > 0:
        if cap1 == cap and cap != 0:
            money += pro_price
            buy -= 1
            cap1 = 1
        else:
            money += ori_price
            cap1 += 1
            buy -= 1
    print(money)
water()

