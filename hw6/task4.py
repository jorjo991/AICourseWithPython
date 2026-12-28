persons = [
    ['Kelly', 'Simpson', 26],
    ['Erika', 'Stephens', 24],
    ['Cheryl', 'Dunn', 30],
    ['Amy', 'Larsen', 49],
    ['Christine', 'Gordon', 23],
    ['Monica', 'Huff', 38],
    ['David', 'Nixon', 36],
    ['Cindy', 'Escobar', 41],
    ['Cindy', 'White', 33],
    ['Joel', 'Hall', 43],
    ['Steven', 'Winters', 28],
    ['Alex', 'Cole', 68],
    ['Alex', 'Smith', 32],
    ['Alex', 'White', 42],
    ['Brittany', 'Thompson', 18],
    ['Ernest', 'Young', 43],
    ['Traci', 'Wells', 38],
    ['Andrew', 'Flores', 61],
    ['Christopher', 'Lewis', 29],
    ['Kevin', 'Willis', 57],
    ['Kayla', 'Lucas', 28],
    ['Michelle', 'Rush', 43],
    ['Thomas', 'Mason', 37]
]

while True:
    name = input("enter name (or stop): ")
    if name == "stop":
        break

    same_name = []
    for person in persons:
        if person[0] == name:
            same_name.append(person)

    if not same_name:
        print("this name is not in the list")
        continue

    surname = input("enter surname (or stop): ")
    if surname == "stop":
        break

    for person in same_name:
        if person[1] == surname:
            print(f"age: {person[2]}")
            break
    else:
        print("this surname is not in the list")
