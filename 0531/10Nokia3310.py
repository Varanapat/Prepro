"""This is Nokia decoding"""
def main(word):
    """DECODING"""
    al_1 = ".,?!-&':"
    al_2 = "abc"
    al_3 = "def"
    al_4 = "ghi"
    al_5 = "jkl"
    al_6 = "mno"
    al_7 = "pqrs"
    al_8 = "tuv"
    al_9 = "wxyz"
    decoded = ""
    i = 0
    while i < len(word):
        letter_now = word[i]
        count = 1
        while i + 1 < len(word) and word[i + 1] == letter_now:
            count += 1
            i += 1
        match letter_now:
            case "1":
                decoded += al_1[(count - 1) % len(al_1)]
            case "2":
                decoded += al_2[(count - 1) % len(al_2)]
            case "3":
                decoded += al_3[(count - 1) % len(al_3)]
            case "4":
                decoded += al_4[(count - 1) % len(al_4)]
            case "5":
                decoded += al_5[(count - 1) % len(al_5)]
            case "6":
                decoded += al_6[(count - 1) % len(al_6)]
            case "7":
                decoded += al_7[(count - 1) % len(al_7)]
            case "8":
                decoded += al_8[(count - 1) % len(al_8)]
            case "9":
                decoded += al_9[(count - 1) % len(al_9)]
            case "0":
                decoded += " " * (count)
            case "_":
                num = ""
                i += 1
                while i < len(word) and word[i] != "/":
                    num += word[i]
                    i += 1
                decoded += num
            case "#":
                if count % 2 == 1:
                    if al_2.islower():
                        al_2,al_3,al_4,al_5 = al_2.upper(),al_3.upper(),al_4.upper(),al_5.upper()
                        al_6,al_7,al_8,al_9 = al_6.upper(), al_7.upper(),al_8.upper(),al_9.upper()
                    else:
                        al_2,al_3,al_4,al_5 = al_2.lower(),al_3.lower(),al_4.lower(),al_5.lower()
                        al_6,al_7,al_8,al_9 = al_6.lower(),al_7.lower(),al_8.lower(),al_9.lower()
                else:
                    continue
        i += 1
    print(decoded)

main(input())

