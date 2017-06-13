import random
right = 0
for i in range(5):
    q = random.randint(1,2)
    ans = input("side left or right ")
    if (ans == "left" and q==1) or (ans == "right" and q==2):
        right = right + 1
print("caught", right)
