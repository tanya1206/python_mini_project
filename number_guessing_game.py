import random

print("Number Guessing Game")

# Computer selects random number
number = random.randint(1, 100)
attempts = 0
max_attempts = 5

while attempts < max_attempts:
    guess = int(input("Guess a number between 1 and 100:"))
    attempts += 1
    
    if guess < number:
        print("Too low! 📉")
    elif guess > number:
        print("Too High! 📈")
    else: 
        score = (max_attempts - attempts + 1) * 10
        print("🎉 Correct! You guessed it")
        print("🏆 Your score is :", score)
        break
else:
    print("😢 You lost! the number was:", number)

