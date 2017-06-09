import random
num = random.randint(10,99)
print("remember", num)
ans = input("what was number ")
if ans == str(num):
    print("nice memory")
else:
    print("no")
