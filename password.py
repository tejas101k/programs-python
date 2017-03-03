import random
letters = "abcd"
password = ""
for i in range(4):
    password = password + random.choice(letters)
print("your password is " + password)
