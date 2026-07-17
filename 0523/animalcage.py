"""Built the cage that fit animal"""
def cagefit():
    """built the cage fit animal"""
    name = input()
    side = input()
    print("-" * (len(name) + 2))
    if side == "Left":
        print("#", name, "|", sep = "")
    elif side == "Right":
        print("|", name, "#", sep = "")
    elif side == "None":
        print("|", name, "|", sep = "")
    else:
        print("#", name, "#", sep = "")
    print("-" * (len(name) + 2))
cagefit()
