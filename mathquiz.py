import random
score = 0
print("math quiz time")
for i in range(3):
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    guess = input("what is " + str(a) + " + " + str(b) + " ")
    if int(guess) == a + b:
        print("correct")
        score = score + 1
    else:
        print("wrong answer is " + str(a + b))
print("final score " + str(score) + " out of 3")
