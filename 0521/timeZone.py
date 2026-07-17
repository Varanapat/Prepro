"""time zone"""
def timezone():
    """time zone calculate"""
    country = input()
    hour = int(input())
    minute = int(input())
    if country in ('Tokyo', 'Toronto'):
        if country == "Toronto":
            hour += + 13
            if hour >= 24:
                hour -= 24
                print(f"Now in Tokyo, it\'s {hour:>02}:{minute:>02}")
            elif hour < 24:
                print(f"Now in Tokyo, it\'s {hour:>02}:{minute:>02}")
        elif country == "Tokyo":
            hour -= 13
            if hour < 0:
                hour = 24 + hour
                print(f"Now in Toronto, it\'s {hour:>02}:{minute:>02}")
            elif hour >= 0:
                print(f"Now in Toronto, it\'s {hour:>02}:{minute:>02}")
    else:
        print("Error, Not Toronto or Tokyo.")
timezone()
