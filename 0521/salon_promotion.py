"""Salon Promotion"""
def promo():
    """cut the hair"""
    hair = int(input())
    if hair % 10 == 0 and hair != 0:
        print("Free")
    else:
        print("Not free")
promo()
