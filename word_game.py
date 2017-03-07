print("word guessing game")
import random
words = ["apple", "mango", "grape"]
word = random.choice(words)
guessed = []
print("guess fruit with 5 letters")
while True:
    letter = input("guess letter ")
    guessed.append(letter)
    if letter in word:
        print("good letter")
    else:
        print("not in word")
    show = ""
    all_found = True
    for w in word:
        if w in guessed:
            show = show + w
        else:
            show = show + "_"
            all_found = False
    print(show)
    if all_found:
        print("you won")
        break
