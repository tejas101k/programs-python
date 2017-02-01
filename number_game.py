import random
number = random.randint(1, 100)
print("guess number 1 to 100")
guess = input("what number ")
if int(guess) == number:
    print("very good")
elif int(guess) > number:
    print("too big")
else:
    print("too small")
print("number was " + str(number))
