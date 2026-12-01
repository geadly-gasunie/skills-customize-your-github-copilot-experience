# 📘 Assignment: Games in Python

## 🎯 Objective

Build a classic Hangman word-guessing game in Python using strings, loops, conditionals, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game State

#### Description
Initialize the game by choosing a random secret word and preparing variables that track the player's guesses and remaining attempts.

#### Requirements
Completed program should:

- Use the provided list of words in `starter-code.py`
- Randomly select one word as the secret word
- Track all correctly and incorrectly guessed letters
- Define a maximum number of incorrect guesses

### 🛠️ Implement the Guessing Loop

#### Description
Create the main game loop that accepts one letter at a time and updates the display after each valid guess.

#### Requirements
Completed program should:

- Prompt the player to enter a letter
- Display the correctly guessed letters and unknown letters in `_ _ _` format
- Update the remaining incorrect guesses when a guess is wrong
- Continue until the word is guessed or the player runs out of attempts
- Display a clear win or lose message at the end
