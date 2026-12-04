# The 2048 Game

A Python implementation of the classic **2048** puzzle game, featuring both a graphical and terminal-based interface, along with an experimental neural network AI that attempts to play the game automatically.

## Features

* **Classic 2048 Gameplay:** Combine identical numbered tiles to reach 2048.
* **Graphical Interface:** Play using a GUI built with Pygame.
* **Terminal Interface:** Play directly in your terminal (TUI).
* **Score Tracking:** Keep track of your score as you play.
* **Game Over Detection:** Automatically detects when no more valid moves are available.
* **Neural Network AI:** An experimental AI that evaluates game states and chooses moves.
* **Evolutionary Optimization:** Improves AI models across multiple generations using performance-based selection and random mutations.

## Technologies Used

* **Python 3**
* **Pygame** – Graphical interface
* **NumPy** – Neural network computations
* **Concurrent Futures** – Parallel model evaluation
* **Object-Oriented Programming**

## Project Structure

```text
The-2048-Game/
│
├── game.py                     # Main 2048 game implementation
├── 2048 Neural Network AI.py   # Neural network AI and evolutionary optimization
├── README.md                   # Project documentation
└── LICENSE                     # MIT License
```

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com
```

### 2. Navigate to the Project Directory
```bash
cd The-2048-Game
```

### 3. Install Dependencies
For the graphical version:
```bash
pip install pygame
```

For the neural network AI:
```bash
pip install numpy
```

## How to Play

Run the game:
```bash
python game.py
```

You will be prompted to select an interface:
```text
TUI or GUI:
```
Enter either `TUI` or `GUI`.

### Controls

| Key | Action |
| :--- | :--- |
| **W** / **Up Arrow** | Move Up |
| **A** / **Left Arrow** | Move Left |
| **S** / **Down Arrow** | Move Down |
| **D** / **Right Arrow** | Move Right |

### Game Rules

1. Use the directional keys to move all tiles.
2. When two tiles with the same number collide, they merge into one tile with their values added together.
3. After a successful move, a new tile appears.
4. Continue merging tiles and increasing your score.
5. The game ends when no valid moves remain.
6. **Goal:** Create a tile with the value **2048**.

## Neural Network AI

The project also includes an experimental neural network that attempts to play 2048 automatically.

The AI uses:
* A feed-forward neural network.
* Two hidden layers with sigmoid activation.
* Four output neurons representing the possible movement directions.
* Multiple models evaluated across generations.
* Selection of the best-performing models.
* Random mutations to explore new model parameters.
* Parallel evaluation using `ProcessPoolExecutor`.

### AI Configuration

| Parameter | Value |
| :--- | :--- |
| **Initial Models** | 50 |
| **Generations** | 100 |
| **Selected Top Models** | 8 |
| **Hidden Layers** | 2 |
| **Neurons per Hidden Layer** | 20 |
| **Output Neurons** | 4 |

Run the AI experiment using:
```bash
python "2048 Neural Network AI.py"
```

The AI evaluates its models by playing multiple games and comparing their average scores.

## Learning Objectives

This project explores several programming concepts:
* Object-Oriented Programming and classes.
* Implementing game logic.
* Working with two-dimensional arrays.
* Handling keyboard input and events.
* Creating graphical interfaces with Pygame.
* Implementing basic neural networks.
* Exploring evolutionary optimization techniques.
* Using parallel processing in Python.

## Future Improvements

* Adding animations and smoother tile transitions.
* Implementing save and load functionality.
* Adding undo functionality.
* Improving the neural network's learning strategy.
* Visualizing AI training progress.
* Adding difficulty levels and customizable board sizes.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for more information.
