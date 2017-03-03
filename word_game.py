import random
words = ["cat", "dog", "rat"]
word = random.choice(words)
print("guess animal with 3 letters")
guess = input("what animal ")
if guess == word:
    print("very good")
else:
    print("no it was " + word)
