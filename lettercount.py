word = input("enter word ")
letter = input("which letter ")
count = 0
for l in word:
    if l == letter:
        count = count + 1
print(str(count))
