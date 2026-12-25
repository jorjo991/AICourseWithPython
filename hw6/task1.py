number = int(input("enter a number: "))

if number < 0:
    print("factorial is not defined for negative numbers")
else:
    factorial = 1
    for i in range(1, number + 1):
        factorial *= i
    print(f"{number}! = {factorial}")
