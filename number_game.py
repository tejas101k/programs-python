import random
number = random.randint(1, 10)
guess = input("guess my number ")
if guess == number:
    print("you won")
else:
    print("wrong")
