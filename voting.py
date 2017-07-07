red = 0
blue = 0
for i in range(3):
    vote = input("vote red or blue ")
    if vote == "red":
        red = red + 1
    elif vote == "blue":
        blue = blue + 1
print("red " + str(red) + " blue " + str(blue))
