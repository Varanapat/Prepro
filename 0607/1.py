"""The winner"""
def main():
    num = int(input())
    winner = {}
    score = []
    for i in range(num):
        name = input()
        winner[name] = 0
    # print(winner)
    while 1:
    # count the vote
        vote = input()
        if vote == "End":
            break
        winner[name] += 1
    max_vote = max(winner.values())
    voted = winner.keys()
    who = []
    for i in voted:
        if  winner[i] == max_vote:
            who.append(i)
    who.sort
    if not max_vote:
        print("Don't have the winner because top score is 0.")
    elif len(who) == 1:
        print(f"The winner is {who}.")
    else:
        print("Can't find the winner.")
        print(f"Top score : " ,",".join(who) + "." )

main()













"""f"""
def  fun_print(lst , max_val):
    """f"""
    lenght = len(lst)
    if not max_val:
        print("Don't have the winner because top score is 0.")
    elif lenght == 1:
        print(f"The winner is {lst[0]}.")
    else :
        print("Can't find the winner.")
        print("Top score : " , ", ".join(lst) , "." , sep="")

def main():
    """f"""
    my_dict = {}
    num = int(input())
    for _ in range(num):
        name = input()
        if name not in my_dict:
            my_dict[name] = 0
    vote = input()
    while vote != "End":
        if vote in my_dict:
            my_dict[vote] +=1
        vote = input()
    max_val = max(my_dict.values())
    lst = []
    lenght = my_dict.keys()
    for i in lenght:
        if my_dict[i] == max_val :
            lst.append(i)
    lst.sort()
    fun_print(lst , max_val)
main()
