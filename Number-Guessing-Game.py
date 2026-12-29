import random

play_again = "yes"
while play_again == "yes":
    attempts = 0
    number =  random.randint(1,100)
    print("I'm thinking of a number between 1 and 100. Can you guess what it is?")

    while True:
        try:
            a = int(input("Enter your guess: "))
            attempts += 1

            if a == number:
                break

            elif a > number:
                print("Your guess is too high. Try again.")

            else:
                print("Your guess is too low. Try again.")

        except ValueError:
            print("Invalid input")

    print("Your guess is correct.")
    print("You guessed the number in", attempts, "attempts.")
    play_again = input("Do you want to play again? (yes/no): ").lower()


