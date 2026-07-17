"""Stradew Valleyy"""
def marriage():
    """This function will find out whether you are ready to get marriage or not"""
    name = input()
    gold = int(input())
    weather = input()
    affection = int(input())
    house = int(input())
    message = f'"I\'ve got this old amulet to sell... but somethin\' '\
        f"tells me yer not ready for it, {name}.\""
    message2 = f'"I can see that sparkle in yer eye, {name}. '\
        'Ye must be head over heels in love.'\
        ' But I\'m afraid a bigger house is essential for a happy marriage."'
    if weather != "rain":
        print("*Old Mariner is missing*")
    elif affection < 10:
        print(message)
    elif house < 2:
        print(message2)
    elif gold < 5000:
        print("*Not enough money*")
    else :
        print("*You can buy the Mermaid's Pendant*")
marriage()
