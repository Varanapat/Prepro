"""Nicotine"""
def conv_time(time):
    a = time.split(":")
    hours = int(a[0]) * 60
    mins = int(a[1])
    return hours + mins

def main():
    nicotine = int(input())
    consume = nicotine * 0.2
    excrete = int(input())
    over_dose = int(input())
    time_keeper = ""
    come,count,remain = 0,0,0
    pretime = ""
    consec = 0
    while True:
        drug = input()
        if drug == "End":
            break
        time = conv_time(drug)
        if not come:
            come += 1
            pre_time = time
            remain += consume
        else:
            if time - pre_time == 1:
                remain += consume
                count += 1
            else:
                time_diff = time - pre_time
                re = int(time_diff * excrete)
                if re >= remain:
                    remain = consume
                else:
                    remain = remain - re + consume
            pre_time = time
            count = 0
        
        if pre_time == "":
            pass
        else:
            if time - pre_time > 1:
                hour = pre_time // 60
                min = pre_time % 60
                take_drug = f"{hour:>02}:{min:>02}"
                time_keeper += str(take_drug) + ", "
                consec = 0
            elif time - pre_time == 1 and consec == 0:
                hour = pre_time // 60
                min = pre_time % 60
                take_drug = f"{hour:>02}:{min:>02}"
                time_keeper += str(take_drug) + ", "
                consec += 1
            elif consec == 1:
                time_keeper += "-"
                consec += 1
            else:
                continue

        if remain > over_dose:
            break
    print(time_keeper.rstrip(", "))
    if remain > over_dose:
        print("Overdose !!!")
    else:
        print(f"Nicotine Remain: {remain:.2f} mgremain")
main()








