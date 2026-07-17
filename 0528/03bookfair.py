"""BOOK FAIR"""
def b_fair():
    """Calculating the fair"""
    b_price = 0
    while True:
        price = int(input())
        if price == -1:
            break
        b_price += price
    if b_price < 750:
        print(f"Total price {b_price:.2f} baht.")
    else:
        if b_price >= 1500:
            print(f"You got discount 20%")
            b_price *= 0.8
        elif b_price >= 1000:
            print(f"You got discount 10%")
            b_price *= 0.9
        elif b_price >= 750:
            print(f"You got discount 5%")
            b_price *= 0.95
        print(f"Total price after discount {b_price:.2f} baht.")
b_fair()