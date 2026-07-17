def taxi():
    """This function helps you calculate the fare"""
    
    distance = int(input())
    
    # Fare structure
    base_fare = 35.00  # Base fare for the first kilometer
    fare_2_10 = 6.50   # Fare per km for 2-10 km
    fare_11_20 = 7.00  # Fare per km for 11-20 km
    fare_21_40 = 8.00  # Fare per km for 21-40 km
    fare_41_60 = 8.50  # Fare per km for 41-60 km
    fare_61_80 = 9.00  # Fare per km for 61-80 km
    fare_81_plus = 10.50  # Fare per km for 81 km and above
    
    if distance <= 1:
        total_fare = base_fare
    elif 1 < distance <= 10:
        total_fare = base_fare + (distance - 1) * fare_2_10
    elif 10 < distance <= 20:
        total_fare = base_fare + 9 * fare_2_10 + (distance - 10) * fare_11_20
    elif 20 < distance <= 40:
        total_fare = base_fare + 9 * fare_2_10 + 10 * fare_11_20 + (distance - 20) * fare_21_40
    elif 40 < distance <= 60:
        total_fare = base_fare + 9 * fare_2_10 + 10 * fare_11_20 + 20 * fare_21_40 + (distance - 40) * fare_41_60
    elif 60 < distance <= 80:
        total_fare = base_fare + 9 * fare_2_10 + 10 * fare_11_20 + 20 * fare_21_40 + 20 * fare_41_60 + (distance - 60) * fare_61_80
    else:
        total_fare = base_fare + 9 * fare_2_10 + 10 * fare_11_20 + 20 * fare_21_40 + 20 * fare_41_60 + 20 * fare_61_80 + (distance - 80) * fare_81_plus
        
    print(f"The total fare is: ${total_fare:.2f}")

taxi()



def taxi():
    """This function helps you calculate the fare"""
    
    distance = int(input("Enter the distance traveled in kilometers: "))
    
    # Fare structure
    base_fare = 35.00  # Base fare for the first kilometer
    fare_rates = [
        (1, 6.50),   # 2-10 km
        (10, 7.00),  # 11-20 km
        (20, 8.00),  # 21-40 km
        (40, 8.50),  # 41-60 km
        (60, 9.00),  # 61-80 km
        (80, 10.50)  # 81+ km
    ]
    
    total_fare = base_fare
    remaining_distance = distance - 1
    
    for limit, rate in fare_rates:
        if remaining_distance <= 0:
            break
        if remaining_distance <= limit:
            total_fare += remaining_distance * rate
            remaining_distance = 0
        else:
            total_fare += limit * rate
            remaining_distance -= limit
    
    if remaining_distance > 0:
        total_fare += remaining_distance * fare_rates[-1][1]
    
    print(f"The total fare is: ${total_fare:.2f}")

taxi()