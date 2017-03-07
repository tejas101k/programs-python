import random
choices = ["rock", "paper", "scissors"]
player_wins = 0
computer_wins = 0
while True:
    computer = random.choice(choices)
    player = input("enter choice ")
    if player == "quit":
        break
    print("you " + player + " computer " + computer)
    if player == computer:
        print("tie game")
    elif (player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock") or (player == "scissors" and computer == "paper"):
        print("you win this round")
        player_wins = player_wins + 1
    else:
        print("computer wins this round")
        computer_wins = computer_wins + 1
    print("score you " + str(player_wins) + " computer " + str(computer_wins))
