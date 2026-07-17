"""Cat mess with keyboard"""
def change(sen):
    result = ""
    for i in sen:
        if i.numeric():
            result += ""
        else:
            result += i
    print(result)
change(input())
