"""This is decrytion"""
def cnu(a):
    """change in to num"""
    a = ord(a)
    return a
def pnu(x):
    """FIND THE DECRYTION"""
    if not x % 97 or not x % 97 % 5:
        x = 20
    elif x % 97 == 1 or (x % 97) % 5 == 1:
        x = 21
    elif x % 97 == 2 or (x % 97) % 5 == 2:
        x = 22
    elif x % 97 == 3 or (x % 97) % 5 == 3:
        x = 23
    elif x % 97 == 4 or (x % 97) % 5 == 4:
        x = 24
    return x
def decrytion(v,w,x,y,z):
    """FINDING THE RESULT"""
    suMmy = pnu(cnu(v)) +pnu(cnu(w)) +pnu(cnu(x)) +pnu(cnu(y)) +pnu(cnu(z))
    print(suMmy)
decrytion(input(),input(),input(),input(),input())
