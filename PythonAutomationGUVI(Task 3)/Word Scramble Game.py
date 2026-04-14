#Word Scramble Game

import random

#List of words
words = ['python','javascript', 'java', 'automation', 'pytest', 'guvi', 'selenium',]

def play_word_scramble():
    # select a random word from the list
    original_word = random.choice(words)

# String manipulation:Scramble and unscramble word

word = random.choice(words)
scrambled_word = "".join(random.sample(word,len(word)))
print(" word scramble game")
print(f"unscrambled word: {scrambled_word}")

#loop:

attempts = 3
while attempts > 0:
     guess = input("Enter your guess: ").lower()
     if guess == scrambled_word:
         print("You guessed the word")
         break
else:
    attempts -= 1
    print(f"wrong attempts: {attempts}")

if attempts == 0:
    print("Game Over", word)


#Run the game
if if_name == word:
    play_word_scramble()

