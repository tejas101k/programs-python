print("age calculator")
birth_year = input("what year were you born ")
age = 2017 - int(birth_year)
print("you are " + str(age) + " years old")
if age < 13:
    print("you are young")
else:
    print("you are older")
