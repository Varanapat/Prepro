"""Decrytion"""
def decrytion(a,b,c,d,e):
    """Decrytion the code"""
    result = 0
    ord(a, b, c, d, e)
    if ord % 60 == 1 or (ord % 60) % 5 == 1:
        result += 20
    if ord % 60 == 2 or (ord % 60) % 5 == 2:
        result += 21
    if ord % 60 == 3 or (ord % 60) % 5 == 3:
        result += 22
    if ord % 60 == 4 or (ord % 60) % 5 == 4:
        result += 23
    if ord % 60 == 5 or (ord % 60) % 5 == 5:
        result += 24
    return result

print(ord(input()),ord(input()),ord(input()),ord(input()),ord(input()))
