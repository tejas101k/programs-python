import time
seconds = input("how many seconds ")
print("timer starting")
for i in range(int(seconds), 0, -1):
    print(i)
    time.sleep(1)
print("time is up")
