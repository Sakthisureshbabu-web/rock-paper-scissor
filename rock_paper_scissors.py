'''
Create a Rock Paper Scissors game in python where players input their choices against a computer that randomly selects
its move with the game showing who won each round.
Add a score counter that tracks player and computer wins, and allow game to continue until the player types 'quit'.
'''

import random


CHOICES = ("rock", "paper", "scissors")
BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}


def main():
    player_score = 0
    computer_score = 0

    print("Rock, Paper, Scissors! Enter rock (r), paper (p), scissors (s), or quit.")

    while True:
        player_choice = input("Your choice: ").strip().lower()
        if player_choice == "quit":
            break
        player_choice = {"r": "rock", "p": "paper", "s": "scissors"}.get(
            player_choice, player_choice
        )
        if player_choice not in CHOICES:
            print("Invalid choice. Please enter rock (r), paper (p), scissors (s), or quit.")
            continue

        computer_choice = random.choice(CHOICES)
        print(f"Computer chose: {computer_choice}")

        if player_choice == computer_choice:
            print("This round is a tie.")
        elif BEATS[player_choice] == computer_choice:
            player_score += 1
            print("You win this round!")
        else:
            computer_score += 1
            print("Computer wins this round.")

        print(f"Score - You: {player_score}, Computer: {computer_score}")

    print(f"Final score - You: {player_score}, Computer: {computer_score}")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
