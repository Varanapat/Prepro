"""to store the water"""
def main():
    """Calculating"""
    volume_water = int(input())
    n_box = int(input())
    i = 0
    volume = 0
    while i < n_box:
        w = int(input())
        l = int(input())
        h = int(input())
        volume += w * l * h
    if volume >= volume_water:
        print("Happy")
    else:
        print("Unhappy")
main()

