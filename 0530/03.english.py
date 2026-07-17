"""accent"""
def acc():
    word = input()
    wordl = len(word)
    word1 = word[1:wordl - 1]
    words = word[0]
    worde = word[wordl]
    word1 = word1.replace("t","")
    print(words + word1 + worde)
acc()
