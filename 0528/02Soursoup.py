#shrimp sour soup (แกงส้มกุ้ง) 80 บาท
#mixed vegetables sour soup (แกงส้มผักรวม) 60 บาท
#papaya sour soup (แกงส้มมะละกอ) 55 บาท
#snapper fish sour soup (แกงส้มปลากะพง) 100 บาท
#cha om shrimp sour soup (แกงส้มชะอมกุ้ง) 100 บาท
#Original Price 55 baht
#Discount 0 baht
#Total 55 baht
"""This is restaurant"""
def restaurant():
    """Calculate the price"""
    ori_price = 0
    buy_res = 0
    while True:
        buy = input()
        if buy == "stop":
            break
        if buy == "shrimp sour soup":
            ori_price += 80
        elif buy == "mixed vegetables sour soup":
            ori_price += 60
        elif buy == "papaya sour soup":
            ori_price += 55
        elif buy == "snapper fish sour soup":
            ori_price += 100
        elif buy == "cha om shrimp sour soup":
            ori_price += 100
        buy_res += 1
    if buy_res >= 3 and ori_price >= 200:
        discount = ori_price * 0.15
    else:
        discount = 0
    print(f"Original Price {ori_price:.0f} baht")
    print(f"Discount {discount:.0f} baht")
    print(f"Total {ori_price - discount:.0f} baht")
restaurant()