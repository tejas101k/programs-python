word = input("enter word ")
letter = input("which letter to count ")
count = 0
for l in word:
    if l == letter:
        count = count + 1
print("letter " + letter + " appears " + str(count) + " times")
