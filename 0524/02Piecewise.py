"""This is limit function"""
def limit():
    """limit function"""
    x = int(input())
    if x <= -1:
        return f"{x ** 2 + 1:.2f}"
    if -1 < x < 2:
        return f"{x + 4:.2f}"
    if x >= 2:
        return "5.00"
    
print(limit())
