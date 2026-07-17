""""THIs IS BUg"""
def main():
    """A"""
    distance = int(input())
    ammo = int(input())
    top = input()
    mid = input()
    bot = input()
    mid = mid[::-1]
    while ammo > 0:
        bug = mid.find("*")
        if bug == -1:
            break
        if bug <= distance:
            mid = mid.replace("*"," ",1)
            ammo -= 1
        elif bug > distance:
            break
    left = mid.count("*")
    if left == 0:
        print("All bugs are gone, Ahahahahaah.")
    else:
        print(f"There are still {left} bugs and {ammo} ammos left.")
    mid = mid[::-1]
    print(top)
    print(mid)
    print(bot)
main()
