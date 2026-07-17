"""this is ELECTRICAL BILL"""
def bill(TV):
    """electrical bill"""
    return f"{(3 * TV) / 1000 * 30:.2f}"

def bill1(Micro):
    """electrical bill"""
    a = int(input())
    return f"{(1 * Micro) / 1000 * 30}"

def bill2(Hair):
    """electrical bill"""
    a = int(input())
    return f"{(0.5 * Hair) / 1000 * 30}"

def bill3(Light):
    """electrical bill"""
    a = int(input())
    return f"{(5 * Light) / 1000 * 30}"

def bill4(Refri):
    """electrical bill"""
    a = int(input())
    return f"{(24 * Refri) / 1000 * 30}"

bill(int(input()))
bill1(int(input()))
bill2(int(input()))
bill3(int(input()))
bill4(int(input()))