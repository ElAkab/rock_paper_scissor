import random

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])
def determine_winner(player, computer):
    if player == computer:
        return 'tie'
    elif ((player == 'rock' and computer == 'scissors') or
          (player == 'paper' and computer == 'rock') or
          (player == 'scissors' and computer == 'paper')):
        return 'player'
    else:
        return 'computer'
def main():
    player_score = 0
    computer_score = 0
    while True:
        player_choice = input("Enter r/p/s or quit to exit: ").lower()
        if player_choice == 'r':
            player_choice = 'rock'
        elif player_choice == 'p':
            player_choice = 'paper'
        elif player_choice == 's':
            player_choice = 'scissors'
        if player_choice == 'quit':
            print("Thanks for playing!")
            break
        if player_choice not in ['rock', 'paper', 'scissors']:
            print("Invalid choice. Please try again.")
            continue
        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")
        winner = determine_winner(player_choice, computer_choice)
        if winner == 'player':
            player_score += 1
            print("You win this round!")
        elif winner == 'computer':
            computer_score += 1
            print("Computer wins this round!")
        else:
            print("It's a tie!")
        print(f"Score - You: {player_score}, Computer: {computer_score}\n")
if __name__ == "__main__":
    main()