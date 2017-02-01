import time
seconds = input("enter seconds ")
print("timer for " + seconds + " seconds")
for i in range(int(seconds), 0, -1):
    print(str(i) + " seconds left")
    time.sleep(1)
print("TIME UP")
