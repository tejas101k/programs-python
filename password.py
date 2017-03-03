import random
small = "abcdefghijklmnop"
big = "ABCDEFG"
numbers = "12345678"
length = input("password length ")
password = ""
for i in range(int(length)):
    all_chars = small + big + numbers
    password = password + random.choice(all_chars)
print("password " + password)
