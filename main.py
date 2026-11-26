def read_vocabulary():
    print("Input a word per line. Press Enter on an empty line to finish.")
    words = []

    while True:
        word = input().strip()
        if word == "":
            break
        words.append(word)

    return words


vocabulary = read_vocabulary()
print(f"You have entered {len(vocabulary)} words.")
print(vocabulary)