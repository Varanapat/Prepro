"""This is for game log in"""
def game():
    """Calculating the REWARDS"""
    log_in = int(input())
    ticket = log_in // 7
    i = 0
    j = 0
    rewards = 0
    rewards1 = 0
    while i <= log_in and j <= log_in:
        if i in (2,4) or (i % 7 == 2 or i % 7 == 4):
            rewards += 1
        elif i == 6 or i % 7 == 6:
            rewards += 2
        if j in (10,20,30,40,50):
            rewards1 += 4
        elif j == 75:
            rewards1 += 10
        elif j >= 100:
            if not j % 50:
                rewards1 += 30
        i += 1
        j += 1
    total = int(rewards + rewards1)
    print(f"Daily Login rewards: {rewards:,} Saint Quartz")
    print(f"Total Login rewards: {rewards1:,} Saint Quartz")
    print(f"Total Saint Quartz: {total:,} Saint Quartz")
    print(f"Summon Ticket: {ticket:,} Ticket")
game()