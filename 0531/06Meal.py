"""Meal encoding"""
def main(word):
    """Encryption"""
    mid = int(len(word) // 2)
    first = word[:mid]
    last = word[mid:]
    new = ""
    for i in range(mid):
        new += last[i] + first[i]
    if len(last) > mid:
        new += last[mid]
    print(new)
main(input())
