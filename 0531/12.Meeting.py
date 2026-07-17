"""Late Meeting"""
def time():
    """TIME"""
    hour = int(input())
    man = int(input())
    sec = int(input())
    when = input()
    finish_in_man = int(input())
    finish_in_sec = int(input())
    man += finish_in_man
    sec += finish_in_sec
    if sec >= 60:
        add_to_man = sec // 60
        sec = sec % 60
        man += add_to_man
    if man >= 60:
        add_to_hour = man // 60
        man = man % 60
        hour += add_to_hour
    if hour >= 12:
        if (hour == 12 and min == 0 and sec != 0) or hour != 12 or (hour == 12 and min != 0):
            switches = (hour // 12) % 2
            hour = hour % 12
            if hour == 0:
                hour = 12
            if switches == 1:
                if when == "am":
                    when = "pm"
                else:
                    when = "am"
    if hour == 0:
        hour = 12
    print(f"{hour:>02}:{man:>02}:{sec:>02} {when}")
time()