import random

while True:
    user_action = input("Enter a choice(rock paper, scissors): ")

    possible_actions = ["rock, paper, scissors"]

    computer_action = random.choice(possible_actions)
    print(f"\nYou chose {user_action}, computer chose{ computer_action}.\n")


    if user_action == computer_action:
        print(f"Both players selected {user_action}. Its a tie!")

    elif user_action == "rock":
        if computer_action == "scissors":
            print("Rock smashes scissors, you win!")
        
        else:

            print("Paper covers rock! You lose!")

    elif user_action == "scissors":
        if computer_action == "paper":
            print("scissors cuts paper, you win!")
        
        else:
            print("Rock smashes scissors, you lose!")


    play_again = input("Play again? (y/n): ")

    if play_again != "y":
        break
        


