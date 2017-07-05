print("simple calculator")
a = input("first number ")
b = input("second number ")
op = input("add minus multiply ")
if op == "add":
    result = int(a) + int(b)
elif op == "minus":
    result = int(a) - int(b)
elif op == "multiply":
    result = int(a) * int(b)
else:
    result = "error"
print("answer is " + str(result))
