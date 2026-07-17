""""North East West South"""
def rightleft():
    """Right OR Left"""
    ori = 0
    while True:
        turn = input()
        if turn == "Stop!!":
            break
        if turn == "Turn Right!":
            ori += 1
        elif turn == "Turn Left!":
            ori -= 1
        elif turn == "Turn Around!":   
            ori += 2
    if ori == 0:
        print("North")
    elif ori == 1:
        print("East")
    elif ori == 2:
        print("south")
    else:
        print("West")
rightleft()
