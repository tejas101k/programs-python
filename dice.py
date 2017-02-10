import random
while True:
    roll = input("roll dice y/n ")
    if roll == "n":
        break
    dice = random.randint(1, 6)
    print("dice shows " + str(dice))
