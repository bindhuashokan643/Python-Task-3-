#Guess the number

import random

#Generate a random number
secret_number = random.randint(1, 100)

print("Welcome to the Guess the Number game")
print("Enter a number between 1 and 100:")

# Variable to store user guess
guess = None
attempts = 0

# Loop
while guess != secret_number:
    guess = int(input("Enter your guess: "))
    attempts += 1
    if guess < secret_number:
        print("Too low! Try again")
    elif guess > secret_number:
        print("Too high! Try again")
    else:
        print("You guessed correctly")
        print(f"It took you {attempts} attempts")
