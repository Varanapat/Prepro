"""This is Beer tid Pro v.PYTHON"""
def PROTIDBEER():
    """This is beer tid proooooooooooooo"""
    ori_price = int(input())
    cap = int(input())
    discount = int(input())
    beer_pro = (1 - (discount) /100) * ori_price
    free_cap = int(input())
    money = int(input())
    cap1 = 0
    beer = 0
    extra_beer = 0
    if cap == 0:
        beer = money // ori_price
        money -= beer * ori_price
    else:
        while money >= ori_price and money >= beer_pro:
            if extra_beer > 0 and money > beer_pro:
                while extra_beer > 0:
                    money -= beer_pro
                    beer += 1
                    cap1 += 1
                    extra_beer -= 1
                    if money < beer_pro:
                        break
                cap1 += free_cap
            elif cap1 >= cap:
                extra_beer = cap1 / 2
                cap1 = 0
            elif not extra_beer:
                money -= ori_price
                beer += 1
                cap1 += 1
    print(beer)
    print(f"{money:.2f}")
PROTIDBEER()
