"""this function helps you calculate the fare"""
def taxi():
    """taxi fare"""
    distance = int(input())
    a = 35.00 # fare for 1
    b = 6.50  # fare for 2-10
    c = 7.00  # fare for 11-20
    d = 8.00  # fare for 21-40
    e = 8.50  # fare for 41-60
    f = 9.00  # fare for 61-80
    g = 10.50 # fare for 81+
    if distance == 1:
        total_fare = a
    elif 1 < distance <= 10:
        total_fare = a + (distance - 1) * b
    elif 10 < distance <= 20:
        total_fare = a + 9 * b + (distance - 10) * c
    elif 20 < distance <= 40:
        total_fare = a + 9 * b + 10 * c + (distance - 20) * d
    elif 40 < distance <= 60:
        total_fare = a + 9 * b + 10 * c + 20 * d + (distance - 40) * e
    elif 60 < distance <= 80:
        total_fare = a + 9 * b + 10 * c + 20 * d + 20 * e + (distance - 60) * f
    else:
        total_fare = a + 9 * b + 10 * c + 20 * d + 20 * e + 20 * f + (distance - 80) * g       
    print(f"{total_fare:.2f}")
taxi()
