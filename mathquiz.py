import random
a = random.randint(1, 5)
b = random.randint(1, 5)
guess = input("what is " + str(a) + " + " + str(b) + " ")
if int(guess) == a + b:
    print("right")
else:
    print("wrong")
