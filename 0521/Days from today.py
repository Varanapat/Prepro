"""function helps you to find out what is the date of that day"""
def date():
    """calculate the date"""
    number = int(input())
    if number % 7 == 1 or number == 1:
        print(f"{number:,} days from today will be Wednesday!")
    elif number % 7 == 2 or number == 2:
        print(f"{number:,} days from today will be Thursday!")
    elif number % 7 == 3 or number == 3:
        print(f"{number:,} days from today will be Friday!")
    elif number % 7 == 4 or number == 4:
        print(f"{number:,} days from today will be Saturday!")
    elif number % 7 == 5 or number == 5:
        print(f"{number:,} days from today will be Sunday!")
    elif number % 7 == 6 or number == 6:
        print(f"{number:,} days from today will be Monday!")
    else:
        print(f"{number:,} days from today will be Tuesday!")
date()
