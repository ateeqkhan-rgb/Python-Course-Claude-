
#                               ------- Mini Project 2: ------- 
#--------------                 Number guessing game

#---- The computer picks a secret number from 1 to 100. The player gets 7 tries and receives "too high" or "too low" hints. Afterwards the game shows the history of guesses.
# Challenge: After the game ends, ask "Play again? (y/n)" and wrap the whole game in a while loop. Second challenge: make the hint smarter by printing "very close" when the
#            guess is within 5 of the secret.


import random

play_again = "y"

while play_again == "y":
    
    secret_number = random.randint(1, 100)
    guesses = []
    
    max_tries = 7
    won = False

    print("\nWelcome to the Number Guessing Game!")
    print("Guess a number between 1 and 100.")
    print("You have 7 tries.")

    while max_tries > 0:
        guess = int(input("Enter Your Guess: "))
        guesses.append(guess)
        max_tries -= 1
    
        if guess == secret_number:
            print("Congrats You have Guessed it.")
            won = True
            break
    
        if abs(guess - secret_number) <= 5:
            print("Very Close!")

        if guess > secret_number:
            print("Too High!")

        else:
            print("Too Low!")
        
        print("Tries Rremaining", max_tries)    

    if not won:
        print("Game Over")
        print("The Secret Number was: ", secret_number)
    
    print("Your Guessing History: ", guesses)   
    
    play_again = input("Play again? (y/n): ").lower()

print("Thanks for playing!")

  