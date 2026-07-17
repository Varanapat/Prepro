"""STARDEW VALLEY"""
#ชื่อพืชผลที่ปลูก (name)
#ระยะเวลาในการเติบโต (growtime >= 1)
#ช่วงของการเก็บเกี่ยว (regrowth >= 1)
#ราคาพืชผลที่ขายได้ต่อต้น (price >= 1)
#จำนวนต้นที่ปลูก (amount >= 1)
#วันที่เริ่มปลูก (1 <= date <= 28)
def stardew():
    name  = input()
    growth = int(input())
    regrowth = int(input())
    price = int(input())
    amount = int(input())
    date = int(input())
    new = date
    come = 0
    count = 0
    while date <= 28:
        if come == 0:
            date += growth
            come += 1
        else:
            date += regrowth
        if date <= 28:
            count += 1
    money = count * price * amount
    come = 0
    if count > 0:
        print(f"The {name} will be harvestable for {count} days in this Season")
        print("Harvestable days:", end = "")
        while new <= 28:
            if come == 0:
                new += growth
                come += 1
            else:
                new += regrowth
            if new <= 28:
                print(f" {new}",end = "")
        print()
    else:
        print(f"The Season will end before you can harvest your {name}")
    print(f"Your income will be {money:,} G")
stardew()