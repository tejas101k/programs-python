import random
score = 0
for i in range(3):
    a = random.randint(1, 5)
    b = random.randint(1, 5)
    guess = input("what is " + str(a) + " + " + str(b) + " ")
    if int(guess) == a + b:
        print("right")
        score = score + 1
    else:
        print("wrong")
print("your score is " + str(score))
