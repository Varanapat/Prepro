"""login rewards"""
def game():
    """Log in rewards"""
    log_in = int(input())
    ticket = log_in // 7
    daily = log_in % 7
    saint = 0
    if daily in (2,3):
        saint += 1
    if daily in (4,5):
        saint += 2
    if daily == 6:
        saint += 4
    saint += 4 * ticket
    #100 แรก 60
    if log_in >= 100:
        count = log_in // 50
        total = count * 30
    else:
        if log_in >= 75:
            total = 30
        elif log_in >= 50:
            j = log_in // 10
            total = j * 4
    total1 = int(total + saint)
    print(f"Daily Login rewards: {saint:,} Saint Quartz")
    print(f"Total Login rewards: {total:,} Saint Quartz")
    print(f"Total Saint Quartz: {total1:,} Saint Quartz")
    print(f"Summon Ticket: {ticket:,} Ticket")
game()


