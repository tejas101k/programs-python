print("body mass calculator")
weight = input("enter weight kg ")
height = input("enter height meters ")
bmi = float(weight) / (float(height) ** 2)
print("your bmi is " + str(round(bmi, 2)))
if bmi < 18.5:
    print("you are thin")
elif bmi < 25:
    print("you are good")
else:
    print("you are fat")





