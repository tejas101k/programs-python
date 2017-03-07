import random
small = "abcdefghijklmnop"
big = "ABCDEFG"
numbers = "12345678"
length = input("new password length ")
new password = ""
for i in range(int(length)):
    all_chars = small + big + numbers
    new password = password + random.choice(all_chars)
print("new password " + password)
