"""calculate the velocity"""
def main():
    """this is the information"""
    distance1 = float(input())
    distance2 = float(input())
    time = float(input())
    velocity = (distance2 - distance1) / time
    print(f"The Velocity is {velocity:.2f} m/s")
main()

