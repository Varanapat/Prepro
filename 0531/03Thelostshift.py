"""lost the shift"""
def shift(sen1):
    """Processing"""
    a = 0
    time = 0
    for i in sen1:
        if i.isupper():
            if a == 0:
                time += 1
            a = 1
        if i.islower():
            if a == 1:
                time += 1
            a = 0
    print(time)
shift()
