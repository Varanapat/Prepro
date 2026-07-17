"""This is instragram"""
def main():
    varia1 = int(input())
    varia2 = int(input())
    varianal = abs(varia1 - varia2)
    if varianal > 100:
        a = "not related"
    elif varianal > 10:
        a = "almost related"
    else:
        a = "related"
    print(a)
main()
