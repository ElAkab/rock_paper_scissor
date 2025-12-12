import random
import tkinter as tk
from tkinter import messagebox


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


class RPSApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rock Paper Scissors")
        self.geometry("360x220")
        self.resizable(False, False)

        self.player_score = 0
        self.computer_score = 0

        self._build_ui()

    def _build_ui(self):
        header = tk.Label(self, text="Rock · Paper · Scissors", font=("Arial", 16, "bold"))
        header.pack(pady=(10, 5))

        self.info_label = tk.Label(self, text="Choose your move:", font=("Arial", 12))
        self.info_label.pack(pady=(0, 8))

        btn_frame = tk.Frame(self)
        btn_frame.pack()

        rock_btn = tk.Button(btn_frame, text="Rock", width=8, command=lambda: self.play('rock'))
        paper_btn = tk.Button(btn_frame, text="Paper", width=8, command=lambda: self.play('paper'))
        scissors_btn = tk.Button(btn_frame, text="Scissors", width=8, command=lambda: self.play('scissors'))

        rock_btn.grid(row=0, column=0, padx=6)
        paper_btn.grid(row=0, column=1, padx=6)
        scissors_btn.grid(row=0, column=2, padx=6)

        self.result_label = tk.Label(self, text="", font=("Arial", 11))
        self.result_label.pack(pady=(10, 6))

        self.score_label = tk.Label(self, text=self._score_text(), font=("Arial", 11, "bold"))
        self.score_label.pack(pady=(0, 8))

        bottom_frame = tk.Frame(self)
        bottom_frame.pack(fill='x', pady=(5, 10))

        reset_btn = tk.Button(bottom_frame, text="Reset", command=self.reset_scores)
        quit_btn = tk.Button(bottom_frame, text="Quit", command=self.quit)

        reset_btn.pack(side='left', padx=12)
        quit_btn.pack(side='right', padx=12)

    def _score_text(self):
        return f"Score — You: {self.player_score}   Computer: {self.computer_score}"

    def play(self, player_choice):
        computer_choice = get_computer_choice()
        winner = determine_winner(player_choice, computer_choice)

        if winner == 'player':
            self.player_score += 1
            outcome = "You win this round!"
        elif winner == 'computer':
            self.computer_score += 1
            outcome = "Computer wins this round!"
        else:
            outcome = "It's a tie!"

        self.result_label.config(text=f"Computer chose: {computer_choice}. {outcome}")
        self.score_label.config(text=self._score_text())

    def reset_scores(self):
        if messagebox.askyesno("Reset scores", "Reset both scores to zero?"):
            self.player_score = 0
            self.computer_score = 0
            self.score_label.config(text=self._score_text())
            self.result_label.config(text="Scores reset.")


def main():
    app = RPSApp()
    app.mainloop()


if __name__ == '__main__':
    main()
