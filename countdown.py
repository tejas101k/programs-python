import time
seconds = input("enter time ")
print("countdown starting")
for i in range(int(seconds), 0, -1):
    print(str(i) + " seconds")
    time.sleep(1)
print("FINISHED")
