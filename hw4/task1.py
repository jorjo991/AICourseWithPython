weight = float(input("enter weight (kg): "))
height = float(input("enter height (m): "))

bmi = weight / height ** 2

print(f"BMI: {bmi:.2f}")

if bmi < 19:
    print("underweight")
elif bmi <= 25:
    print("normalweight")
else:
    print("overweight")
