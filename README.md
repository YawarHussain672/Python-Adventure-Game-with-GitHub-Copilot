# 🏆 Treasure Quest: Text-Based Adventure Game

A Python-based text-based adventure game where players explore locations, make choices, and complete a treasure-hunting quest.

## 🎮 About

Treasure Quest is an interactive command-line game that demonstrates fundamental Python concepts including variables, lists, loops, conditionals, and functions. Players take on the role of an explorer searching for legendary treasure hidden in an ancient land.

## 🚀 How to Play

### Prerequisites
- Python 3.x installed on your system

### Running the Game

```bash
python adventure_game.py
```

### Gameplay

1. Enter your name when prompted
2. Choose between two paths:
   - **Dark Forest** - Navigate through mysterious woods
   - **Mysterious Cave** - Explore underground passages
3. Make strategic choices at each decision point
4. Find the treasure to win, or face the consequences of poor decisions!

## 🗺️ Game Flow

```
Start → Choose Path → Make Decisions → Win/Lose → Restart?
         ↓                    ↓
    ┌────┴────┐         ┌────┴────┐
    │ Forest  │         │  Cave   │
    └────┬────┘         └────┬────┘
         │                   │
    ┌────┴────┐         ┌────┴────┐
    │River/   │         │Torch/   │
    │Tree     │         │Dark     │
    └─────────┘         └─────────┘
```

## 📁 Project Structure

```
Python Adventure Game with GitHub Copilot/
├── adventure_game.py    # Main game script
├── README.md            # Project documentation
└── report.md            # Development report
```

## 🐍 Python Concepts Used

| Concept | Example |
|---------|---------|
| Variables | `player_name`, `choice`, `result` |
| Lists | `valid_choices = ["1", "2"]` |
| Loops | `while True` for game loop |
| Conditionals | `if-else` for branching paths |
| Functions | `start_game()`, `forest_path()`, `cave_path()` |

## 📝 License

This project is open source and available for educational purposes.

## 👤 Author

Created as a Python learning project with GitHub Copilot assistance.
