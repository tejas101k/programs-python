import random
colors = ["red", "green", "blue", "yellow"]
answer = random.choice(colors)
guess = input("guess my color ")
if guess == answer:
    print("correct")
else:
    print("no it was " + answer)
