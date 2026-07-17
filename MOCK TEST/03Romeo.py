"""ROMEO"""
def romy():
    hour = int(input())
    min = int(input())
    hour = hour * 60
    total = hour + min
    total = total - 15
    hour = total // 60
    min = total % 60
    print(f"{hour}:{min}")
romy()