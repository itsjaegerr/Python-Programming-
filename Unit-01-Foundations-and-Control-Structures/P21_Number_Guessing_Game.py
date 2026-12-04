import random

target_number = random.randint(1, 100)
guess = None

print("I have selected a number between 1 and 100. Can you guess it?")

while guess != target_number:
    guess = int(input("\nEnter your guess: "))
    
    if guess > target_number:
        print("**Too high! Try a lower number.**")
    elif guess < target_number:
        print("**Too low! Try a higher number.**")
    else:
        print(f"**Congratulations! You found the correct number: {target_number}**")