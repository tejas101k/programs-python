a = input("first number ")
b = input("second number ")
op = input("add or minus ")
if op == "add":
    result = int(a) + int(b)
    print("answer is " + str(result))
elif op == "minus":
    result = int(a) - int(b)
    print("answer is " + str(result))
else:
    print("unknown operation")
