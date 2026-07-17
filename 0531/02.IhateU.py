"""I hate u"""
def change_u(sen):
    """Vhange u in to position"""
    result = ""
    for i in range(len(sen)):
        if sen[i] == "u" or sen[i] == "U":
            result += i
        else:
            result += sen[i]
    print(result)
change_u(input())
