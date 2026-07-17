"""ceasar shift"""
def code():
    """Helping you find the code"""
    char = int(ord(input()))
    char1 = int(ord(input()))
    char2 = int(ord(input()))
    char3 = int(ord(input()))
    move = input().upper()
    shift = (abs(((char // 10) % 10) - (char % 10)) * 2)
    shift1 = (abs(((char1 // 10) % 10) - (char1 % 10)) * 2)
    shift2 = (abs(((char2 // 10) % 10) - (char2 % 10)) * 2)
    shift3 = (abs(((char3 // 10) % 10) - (char3 % 10)) * 2)
    print(type(shift))
    if move == "RIGHT":
        char = char + shift
        if char > 90:
            char = ord("A") + (91 - char)
        char1 = char1 + shift1
        if char1 > 90:
            char1 = ord("A") + (91 - char1)
        char2 = char2 + shift2
        if char2 > 90:
            char2 = ord("A") + (91 - char2)
        char3 = char3 + shift3
        if char3 > 90:
            char3 = ord("A") + (91 - char3)
    else:
        char = char - shift
        if char < 65:
            char = ord("Z") - (64 - char)
        char1 = char1 - shift1
        if char1< 65:
            char1 = ord("Z") - (64 - char1)
        char2 = char2 - shift2
        if char2 < 65:
            char2 = ord("Z") - (64 - char2)
        char3 = char3 - shift3
        if char3 < 65:
            char3 = ord("Z") - (64 - char3)
    print(chr(char3), chr(char2), chr(char1), chr(char), sep = "-")
code()