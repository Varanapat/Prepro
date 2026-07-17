"""This is Nicotine"""
def conv_time(a):
    """CONV INTO MINS"""
    hours = int(a[:2]) * 60
    mns = int(a[3:])
    return hours + mns
def main():
    """MAIN PART"""
    nicotine = float(input())
    consime = float(0.2 * nicotine)
    exc = float(input())
    over_dose = float(input())
    prev_time = ""
    time_keeper = ""
    remain = 0
    count = 0
    while True:
        drug = input()
        if drug == "End":
            break
        time = conv_time(drug)
        # the time taken the nicotine
        if prev_time != "":
            if time - prev_time == 1:
                if count == 0:
                    time_keeper += "-"
                    count += 1
            else:
                if count > 0:
                    time_keeper += conv_to_origin(prev_time)
                    time_keeper += ", " + conv_to_origin(time)
                else:
                    time_keeper += ", " + conv_to_origin(time)
                count = 0
        else:
            time_keeper += ", " + conv_to_origin(time)
        #the remain of nicotine in the body
        if prev_time == "":
            prev_time = time
            remain += consime
        else:
            diff = time - prev_time
            if diff == 1:
                remain += consime
            else:
                release = diff * exc
                if release >= remain:
                    remain = consime
                else:
                    remain = remain - release + consime
            prev_time = time
        # if over_dose
        if remain > over_dose:
            break
    if time_keeper[-1] == "-":
        time_keeper += ", " + conv_to_origin(time)
    print(time_keeper.lstrip(", "))
    if remain > over_dose:
        print("Overdose !!!")
    else:
        print(f"Nicotine Remain: {remain:.2f} mg")

def conv_to_origin(abc):
    hour = abc // 60
    mn = abc % 60
    if hour < 0:
        hour += 24
    ori = f"{hour:>02}:{mn:>02}"
    return ori

main()