import random

def get_computer_choice():
    return random.choice(['snake', 'water', 'gun'])

def determine_winner(user, computer):
    if user == computer:
        return "Draw"
    
    # Winning conditions for user
    if (user == 'snake' and computer == 'water') or \
       (user == 'water' and computer == 'gun') or \
       (user == 'gun' and computer == 'snake'):
        return "You Win"
    else:
        return "Computer Wins"

def play_game():
    print("🐍 Snake Water Gun Game")
    print("Choices: snake, water, gun")
    
    user_score = 0
    computer_score = 0

    rounds = int(input("Enter number of rounds: "))

    for i in range(rounds):
        print(f"\nRound {i+1}")
        user_choice = input("Enter your choice: ").lower()
        
        if user_choice not in ['snake', 'water', 'gun']:
            print("Invalid choice! Try again.")
            continue
        
        computer_choice = get_computer_choice()
        print("Computer chose:", computer_choice)
        
        result = determine_winner(user_choice, computer_choice)
        print("Result:", result)
        
        if result == "You Win":
            user_score += 1
        elif result == "Computer Wins":
            computer_score += 1

    print("\nFinal Score:")
    print("You:", user_score)
    print("Computer:", computer_score)

    if user_score > computer_score:
        print("🏆 You are the overall winner!")
    elif computer_score > user_score:
        print("💻 Computer wins the game!")
    else:
        print("🤝 It's a draw!")

# Run the game
play_game()