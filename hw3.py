sentence = "Python is an interesting programming language"

print(len(sentence))
print(sentence[0:10])
print(sentence[-10:])

new_sentence = sentence.replace("interesting", "powerful")
print(new_sentence)

print(new_sentence.upper())

print(new_sentence.lower())


name = input("enter name: ")
surname = input("enter surname: ")
age = int(input("enter age: "))
city = input("enter city: ")
favorite_language = input("enter favorite programming language: ")
hobby = input("enter hobby: ")

print("========== MY PROFILE ==========")
print()
print(f"Name: {name} {surname}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favorite programming language: {favorite_language}")
print(f"Hobby: {hobby}")
print()
print("================================")
