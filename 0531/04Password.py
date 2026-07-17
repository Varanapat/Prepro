"""Password"""
def pass_word(pas1):
    """create a password"""
    for i in range(len(pas1)):
        if pas1.isalpha():
            print(pas1[::-1],end = "")
            if i == (len(pas1) -1):
                print("2024")
            else:
                print("2024_",end = "")
        else:
            print("Only use alphabetical password.")
            break
pass_word(input())

def checked(pas1):
    """Check if password is number"""
    a = 0
    for i in pas1:
        if i.isnumeric():
            a -= 1
            break
        else:
            a += 0
    return a
def create(pas1):
    """Create"""
    passe = checked(pas1)
    new = pas1[::-1].capatalize()
    if passe == 0:
        for i in range(len(pas1)):
            print(new,end = "")
            if i == (len(pas1) -1):
                print("2024")
            else:
                print("2024_",end = "")
    else:
        print("Only use alphabetical password.")


