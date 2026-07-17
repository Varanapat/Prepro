"""Nicotine"""
def conv_time(time):
    hours, minute = time.split(":")
    hours = int(hours) * 60
    mins = int(minute)
    return hours + mins
def main():
    time_keep = ""
    while True:
        time = input()
        if time == "End":
            break
        time_keep += str(time) + ", "
        time = conv_time(time)
    print(time)
    
main()