import random
import tkinter as tk
from tkinter import ttk

from rock_paper_scissors import BEATS, CHOICES


def get_round_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return None
    if BEATS[player_choice] == computer_choice:
        return "player"
    return "computer"


def main():
    root = tk.Tk()
    root.title("Rock Paper Scissors")
    root.resizable(False, False)

    player_score = 0
    computer_score = 0
    tie_score = 0
    game_over = False
    move_buttons = []
    result_text = tk.StringVar(value="Choose a move to start.")
    score_text = tk.StringVar()

    def update_scoreboard():
        rounds_played = player_score + computer_score + tie_score
        score_text.set(
            f"Rounds played: {rounds_played}\n"
            f"Player wins: {player_score}\n"
            f"Computer wins: {computer_score}\n"
            f"Ties: {tie_score}"
        )

    update_scoreboard()

    def play(player_choice):
        if game_over:
            return

        nonlocal player_score, computer_score, tie_score
        computer_choice = random.choice(CHOICES)
        winner = get_round_winner(player_choice, computer_choice)

        if winner == "player":
            player_score += 1
        elif winner == "computer":
            computer_score += 1
        else:
            tie_score += 1

        result_text.set(
            f"You chose {player_choice}. Computer chose {computer_choice}."
        )
        update_scoreboard()

    def stop_game():
        nonlocal game_over
        if game_over:
            return

        game_over = True
        for button in move_buttons:
            button.state(["disabled"])

        rounds_played = player_score + computer_score + tie_score
        if rounds_played == 0:
            result_text.set("No rounds were played.")
        elif player_score == computer_score:
            result_text.set("The game ends in a tie.")
        elif player_score > computer_score:
            result_text.set("You are the winner!")
        else:
            result_text.set("The computer is the winner.")

    def reset_score():
        nonlocal player_score, computer_score, tie_score, game_over
        player_score = 0
        computer_score = 0
        tie_score = 0
        game_over = False
        for button in move_buttons:
            button.state(["!disabled"])
        result_text.set("Choose a move to start.")
        update_scoreboard()

    frame = ttk.Frame(root, padding=20)
    frame.pack()

    ttk.Label(frame, text="Rock Paper Scissors", font=("", 16, "bold")).pack(pady=(0, 8))
    ttk.Label(frame, text="Choose your move:").pack(pady=(0, 8))

    button_frame = ttk.Frame(frame)
    button_frame.pack(pady=(0, 12))
    for choice in CHOICES:
        button = ttk.Button(
            button_frame,
            text=choice.title(),
            command=lambda move=choice: play(move),
        )
        button.pack(side=tk.LEFT, padx=4)
        move_buttons.append(button)

    ttk.Label(frame, textvariable=result_text, justify=tk.CENTER).pack(pady=(0, 8))
    scoreboard = ttk.LabelFrame(frame, text="Scoreboard", padding=8)
    scoreboard.pack(fill=tk.X, pady=(0, 12))
    ttk.Label(
        scoreboard,
        textvariable=score_text,
        justify=tk.LEFT,
        font=("", 11, "bold"),
    ).pack(anchor=tk.W)
    ttk.Button(frame, text="Stop Game", command=stop_game).pack(pady=(0, 6))
    ttk.Button(frame, text="Reset Score / New Game", command=reset_score).pack()

    root.mainloop()


if __name__ == "__main__":
    main()
