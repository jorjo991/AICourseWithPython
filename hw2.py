import math

a = int(input("enter first leg: "))
b = int(input("enter second leg: "))
c = math.sqrt(a*a + b*b)
area = a * b / 2
print("hypotenuse:", c)
print("area:", area)

time = int(input("enter time in seconds: "))
hours = time // 3600
minutes = (time % 3600) // 60
seconds = time % 60
print(hours, "hours,", minutes, "minutes,", seconds, "seconds")



