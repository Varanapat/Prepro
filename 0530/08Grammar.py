"""Grammar Editor"""
def gram(sen):
    """Finding the mistake"""
    sen = sen.capitalize()
    finish = sen[len(sen)]
    if finish != "?":
        print(sen, end = ".")
    else:
        print(sen)
gram(input())
