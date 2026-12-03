# Rock Paper Scissors

A small Python project with two ways to play Rock Paper Scissors against the computer: a command-line game and a graphical desktop app.

## Project structure

- `rock_paper_scissors.py` — command-line game and shared game rules.
- `rock_paper_scissors_gui.py` — Tkinter desktop interface; imports the choices and rules from the command-line module.
- `.gitignore` — excludes Python bytecode cache files.

## Game specifications

- The computer randomly chooses rock, paper, or scissors each round.
- Rock beats scissors, paper beats rock, and scissors beats paper.
- Matching choices result in a tie.
- The command-line version tracks player and computer wins and continues until you enter `quit`. It accepts full choice names or `r`, `p`, and `s`.
- The graphical version tracks rounds played, player wins, computer wins, and ties. Use **Stop Game** to end and see the overall result, or **Reset Score / New Game** to start over.
- Invalid command-line choices are rejected without playing a round.

## Requirements

- Python 3
- Tkinter for the graphical version (usually included with standard Python installations)

No third-party Python packages are required.

## Run the project

Open a terminal in the project folder and run either version:

```powershell
py rock_paper_scissors.py
```

```powershell
py rock_paper_scissors_gui.py
```

If the `py` launcher is unavailable, use `python` instead:

```powershell
python rock_paper_scissors.py
python rock_paper_scissors_gui.py
```
