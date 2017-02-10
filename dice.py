import random
while True:
    roll = input("roll dice y/n ")
    if roll == "n":
        print("bye")
        break
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    total = dice1 + dice2
    print("first dice " + str(dice1))
    print("second dice " + str(dice2))
    print("total is " + str(total))
