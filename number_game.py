import random
number = random.randint(1, 100)
print("i have secret number")
while True:
    guess = input("guess number ")
    if int(guess) == number:
        print("you win")
        break
    elif int(guess) > number:
        print("too big")
    else:
        print("too small")
