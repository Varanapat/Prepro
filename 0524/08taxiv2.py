"""this function helps you calculate the fare"""
def taxi_fare(distance):
    """taxi fare"""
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
    return f"{total_fare:.2f}"
def taxi_fare_for_all(d1,d2,d3):
    """separate all the fare"""
    fare_d1 = float(taxi_fare(d1)) #fare rate to Cha-ngon's house
    fare_d2 = float(taxi_fare(d2)) #fare rate to Laong-Dao's house
    fare_d3 = float(taxi_fare(d3)) #fare rate to sakao-Duean's house
    Cha = round(fare_d1 / 3)
    Laong = round(fare_d2 / 2)
    Sakao = fare_d3 - Cha - Laong
    print(f"At Cha-ngon's home: {fare_d1:.2f} baht")
    print(f"Cha-ngon pay {Cha:.2f} baht.")
    print(f"At Laong-Dao's home: {fare_d2:.2f} baht")
    print(f"Laong-Dao pay {Laong:.2f} baht.")
    print(f"At Sakao-Duean's home: {fare_d3:.2f} baht")
    print(f"Sakao-Duean pay {Sakao:.2f} baht.")
taxi_fare_for_all(int(input()),int(input()),int(input()))
