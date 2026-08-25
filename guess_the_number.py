import random

def guess_the_number():
    number = random.randint(1, 100)
    print("Welcome to the Guess the Number game!")
    print("I'm thinking of a number between 1 and 100. Can you guess what it is?")
    
    while True:
        guess = int(input("Enter your guess: "))
        
        if guess < number:
            print("Your guess is too low. Guess again.")
        elif guess > number:
            print("Your guess is too high. Guess again.")
        else:
            print("Congratulations! You guessed the number correctly!")
            break

if __name__ == "__main__":
    guess_the_number()