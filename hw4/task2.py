num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))
operator = input("enter operator (+, -, *, /): ")

if operator == "+":
    print(f"{num1} + {num2} = {num1 + num2}")
elif operator == "-":
    print(f"{num1} - {num2} = {num1 - num2}")
elif operator == "*":
    print(f"{num1} * {num2} = {num1 * num2}")
elif operator == "/":
    if num2 == 0:
        print("division by zero is not allowed")
    else:
        print(f"{num1} / {num2} = {num1 / num2}")
else:
    print("invalid operator")
