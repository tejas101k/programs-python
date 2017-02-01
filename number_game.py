import random
number = random.randint(1, 10)
print("i think of number 1 to 10")
guess = input("what is my number ")
if int(guess) == number:
    print("you are right")
else:
    print("wrong it was " + str(number))
