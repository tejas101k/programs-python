red = 0
blue = 0
print("voting time")
for i in range(3):
    vote = input("vote red or blue ")
    if vote == "red":
        red = red + 1
    elif vote == "blue":
        blue = blue + 1
print("results")
print("red got " + str(red) + " votes")
print("blue got " + str(blue) + " votes")
if red > blue:
    print("red wins")
elif blue > red:
    print("blue wins")
else:
    print("tie game")
