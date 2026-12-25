amount = 50

print(f"amount to pay: {amount} GEL")

while amount > 0:
    banknote = int(input("insert a banknote (5, 10, 20): "))

    if banknote not in (5, 10, 20):
        print("please insert a valid banknote")
        continue

    amount -= banknote
    if amount > 0:
        print(f"remaining amount: {amount} GEL")

print("payment completed")
print(f"your change: {-amount} GEL")
