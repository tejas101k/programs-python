score = 0
print("math quiz")
answer1 = input("what is 2+3 ")
if answer1 == "5":
    print("correct")
    score = score + 1
else:
    print("wrong answer")
answer2 = input("what is 4-1 ")
if answer2 == "3":
    print("correct")
    score = score + 1
else:
    print("wrong answer")
print("you got " + str(score) + " out of 2")
