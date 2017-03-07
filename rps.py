import random
choices = ["rock", "paper", "scissors"]
computer = random.choice(choices)
player = input("rock paper scissors ")
print("you " + player)
print("computer " + computer)
if player == computer:
    print("tie")
elif player == "rock" and computer == "scissors":
    print("you win")
elif player == "paper" and computer == "rock":
    print("you win")
elif player == "scissors" and computer == "paper":
    print("you win")
else:
    print("computer wins")
