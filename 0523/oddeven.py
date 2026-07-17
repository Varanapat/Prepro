"""separate the number between odd and even num"""
def oddeven():
    """separate odd and even num"""
    num =int(input())
    num = bool(num % 2)
    words = ("Even", "Odd")
    word = words[num]
    print(word)
oddeven()
"""Industries Enterprise"""