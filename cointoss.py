import random
coin = ["head", "tail"]
toss = random.choice(coin)
guess = input("head or tail ")
if guess == toss:
    print("right")
else:
    print("wrong")
