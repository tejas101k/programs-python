import random
letters = "abcdefgh"
numbers = "1234"
password = ""
for i in range(6):
    password = password + random.choice(letters + numbers)
print("password " + password)
