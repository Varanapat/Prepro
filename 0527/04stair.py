"""Upside down stair"""
def main(a):
    """STAIR"""
    for i in range(a):
        for j in range(a):
            if j >= i:
                print("*",end = "")
            else:
                print(" ", end = "")
        print()
main(int(input()))
