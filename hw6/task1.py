numbers = [12, 7, 25, 4, 18, 9]

total = 0
count = 0

for number in numbers:
    total += number
    count += 1

average = total / count

print(f"numbers: {numbers}")
print(f"sum: {total}")
print(f"average: {average}")
