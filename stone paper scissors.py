import random

def get_user_choice():
    print("\nChoose one: stone, paper, or scissors")
    user = input("Your choice: ").lower()
    while user not in ["stone", "paper", "scissors"]:
        print("Invalid choice! Try again.")
        user = input("Your choice: ").lower()
    return user

def get_computer_choice():
    return random.choice(["stone", "paper", "scissors"])

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

# Main Game Loop
while True:
    user_choice = get_user_choice()
    computer_choice = get_computer_choice()

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    
    result = determine_winner(user_choice, computer_choice)
    print(f"\nResult: {result}")
    
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break
