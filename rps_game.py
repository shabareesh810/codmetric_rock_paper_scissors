# Codmetric Task 5 - Rock-Paper-Scissors
import random

CHOICES = ["rock", "paper", "scissors"]
WIN_MAP = {("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")}

def get_user_choice():
    while True:
        choice = input("Choose [r]ock, [p]aper, [s]cissors or [q]uit: ").strip().lower()
        short = {"r": "rock", "p": "paper", "s": "scissors", "q": "q"}.get(choice, None)
        if short == "q":
            return "quit"
        if short in CHOICES:
            return short
        if choice in CHOICES:
            return choice
        print("Invalid choice. Try r/p/s or full word.")

def play_round():
    user = get_user_choice()
    if user == "quit":
        return None, None, None
    comp = random.choice(CHOICES)
    if user == comp:
        result = "draw"
    elif (user, comp) in WIN_MAP:
        result = "win"
    else:
        result = "lose"
    print(f"You: {user}  |  Computer: {comp}  ->  {result.upper()}")
    return user, comp, result

def main():
    print("=== Rock-Paper-Scissors ===")
    wins = losses = draws = 0
    while True:
        user, comp, result = play_round()
        if user is None:
            break
        if result == "win": wins += 1
        elif result == "lose": losses += 1
        else: draws += 1
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            break
    total = wins + losses + draws
    print(f"\nGames: {total} | Wins: {wins} | Losses: {losses} | Draws: {draws}")
    print("Thanks for playing!")

if __name__ == "__main__":
    main()
