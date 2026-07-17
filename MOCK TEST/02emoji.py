"""This is emoji"""
def main():
    feeling = input()
    message = input()
    if feeling == "Tired":
        print(f"\"{message}\"")
        print("(=_=)")
    elif feeling == "Sad":
        print(f">>'{message}'<<")
        print("\ToT/")
    elif feeling == "Happy":
        print(f"\\\"{message}\"//")
        print("(^o^)")
    elif feeling == "Angry":
        print(f"!!!'{message}'!!!")
        print("(*O_O*)")
    elif feeling == "Shy":
        print(f"<\"\'{message}\'\">")
        print("(^///^)")
    else:
        print("\\'?'/")
main()