a = float(input("enter first number: "))
b = float(input("enter second number: "))
c = float(input("enter third number: "))

if a == b or a == c or b == c:
    print("please enter different numbers")
else:
    if a > b and a > c:
        largest = a
    elif b > a and b > c:
        largest = b
    else:
        largest = c
    print(f"the largest number is {largest}")
