"""Game Gacha"""
def gacha():
    money = int(input())
    while money >= 1200:
        ga = input()
        gaa = input()
        b = ga.count("B") + gaa.count("B")
        y = ga.count("Y") + gaa.count("B")
        r = ga.count("R") + gaa.count("B")
        money -= 1200
        if money < 1200 or r >= 10:
            break
    print("---Result---")
    print(f"1 star : {b}")
    print(f"2 stars: {y}")
    print(f"3 stars: {r}")
    if r >= 10:
        print("Congratulations!")
    print(f"You have {money} pyroxene.")
gacha()
