import random
number = random.randint(1, 100)
tries = 0
print("number guessing game")
while True:
    tries = tries + 1
    guess = input("your guess ")
    if int(guess) == number:
        print("you win in " + str(tries) + " tries")
        break
    elif int(guess) > number:
        print("go down")
    else:
        print("go up")
