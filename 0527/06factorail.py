"""factorial NUMBER"""
def main(a = int(input())):
    result = 1
    if a < 0:
        return "ERROR"
    if a == 0:
        return "0"
    for i in range(2,a + 1):
        result *= i
    return result

print(main())

