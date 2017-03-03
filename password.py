import random
letters = "abcdefghijklmnop"
numbers = "12345678"
length = input("how long password ")
password = ""
for i in range(int(length)):
    password = password + random.choice(letters + numbers)
print("your new password is " + password)
