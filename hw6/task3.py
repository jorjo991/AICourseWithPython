import random

numbers = []
for i in range(20):
    numbers.append(random.randint(-50, 50))

even_numbers = []
for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print(f"all numbers: {numbers}")
print(f"even numbers: {even_numbers}")
