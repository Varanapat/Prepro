"""Gacha game"""
def gacha():
    """estimate"""
    Pyroxene = int(input())
    Gacha = Pyroxene // 120
    Pyroxene = Pyroxene - (Gacha * 120)
    print(f"You can pull {Gacha} times\nYou have {Pyroxene} Pyroxene left.")
gacha()
