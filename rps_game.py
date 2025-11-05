import random

def get_computer_choice():
    """Generates the computer's choice randomly."""
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)

def determine_winner(user_choice, computer_choice):
    """Compares the two choices to determine the winner."""
    if user_choice == computer_choice:
        return "It's a tie!"
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'scissors' and computer_choice == 'paper') or \
         (user_choice == 'paper' and computer_choice == 'rock'):
        return "You win!"
    else:
        return "Computer wins!"

def play_game():
    """Main function to run the Rock, Paper, Scissors game."""
    print("--- Rock, Paper, Scissors ---")
    
    # 1. Get user input
    user_choice = input("Enter your choice (rock, paper, or scissors): ").lower()
    
    # Basic input validation
    if user_choice not in ['rock', 'paper', 'scissors']:
        print("Invalid choice. Please choose rock, paper, or scissors.")
        return

    # 2. Get computer choice
    computer_choice = get_computer_choice()
    
    # 3. Display results
    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    
    # 4. Determine and display winner
    result = determine_winner(user_choice, computer_choice)
    print(f"\nResult: {result}")
    
# Start the game when the script is run
if __name__ == "__main__":
    play_game()
