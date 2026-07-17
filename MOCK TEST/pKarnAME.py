"""PUZZLE"""
def main():
    puzzle = input()
    solved = input()
    time = input()
    a = int(time[:2]) * 60
    b = int(time[3:])
    time_A = a + b
    finish = ""
    long = len(solved)
    count = 0
    for i in range(long):
        letter1 = ord(puzzle[i])
        letter2 = ord(solved[i])
        forward = letter2 - letter1
        if forward < 0:
            forward += 26
        backward = 26 - forward
        select = less(forward,backward)
        if select <= time_A:
            time_A -= select
            finish += chr(letter2)
            count += select
        else:
            if select == forward:
                lu = letter1 + time_A
                finish += up(letter1,time_A)
            else:
                finish += down(letter1,time_A)
            time_A = 0
    if time_A:
        print(count)
        hour = time_A // 60
        min = time_A % 60
        print(f"{hour:>02}:{min:>02}")
    else:
        print("You don't make it in time!!!")
        print(finish)
def less(x,y):
    """FIND the smallest"""
    if x > y:
        return y
    if y > x:
        return x
def up(letter1,time_A):
    """For turnning"""
    lu = letter1 + time_A
    if lu > 90:
        while lu > 90:
            lu -= 26
    finish += chr(lu)
    return finish
def down(letter1,time_A):
    """for turnning"""
    li = letter1 - time_A
    if li < 65:
        while li < 65:
            li += 26
    finish += chr(li)
    return finish
main()
