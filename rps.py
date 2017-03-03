import random
choices = ["rock", "paper"]
computer = random.choice(choices)
player = input("rock or paper ")
print("computer chose " + computer)
if player == computer:
    print("same")
else:
    print("different")
