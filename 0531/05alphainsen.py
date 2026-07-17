"""ALPHA IN THE SEN"""
def main(sen):
    """Find the alphabet"""
    sen = sen.upper()
    set = ""
    for i in sen:
        if i not in set and i.isalpha():
            set += i
    print(set, sep = " a")
main(input())