import random

secret = random.randint(1, 100)
lives = 5

print("guess the number from 1 to 100")

while lives > 0:
    guess = int(input(f"lives: {lives}, enter your guess: "))

    if guess == secret:
        print("you won!")
        break

    lives -= 1
    if secret > guess:
        print("the secret number is greater")
    else:
        print("the secret number is less")
else:
    print(f"you lost, the number was {secret}")
