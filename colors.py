import random
colors = ["red", "green", "blue", "yellow"]
answer = random.choice(colors)
guess = input("guess color ")
if guess == answer:
    print("right color")
else:
    print("wrong it was " + answer)
