def get_longer_word(word1: str, word2: str) -> str:
    x = len(word1)
    y = len(word2)

    if (x>=y):
        return (word1)

    elif (y>x):
        return (word2)



# do not modify below this line
print(get_longer_word("yellow", "orange"))
print(get_longer_word("red", "blue"))
print(get_longer_word("green", "blue"))
