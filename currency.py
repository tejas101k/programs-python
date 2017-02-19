print("money converter")
from_money = input("from rupees/dollars ")
to_money = input("to rupees/dollars ")
amount = input("enter amount ")
if from_money == "rupees" and to_money == "dollars":
    result = float(amount) * 0.012
elif from_money == "dollars" and to_money == "rupees":
    result = float(amount) * 83
else:
    result = amount
print(amount + " " + from_money + " = " + str(result) + " " + to_money)
