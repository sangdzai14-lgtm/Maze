# Maze Pro: Logic and Generation Guide

Welcome to the **Maze Pro Developer Edition**. This project generates, solves, and plays mazes locally using Python and Pygame.

---

## 🚀 Quick Start
1. **Install Pygame:** `pip install pygame`
2. **Run Application:** `python maze_project/main.py`

---

## 🛠️ Maze Generation Process (Step-by-Step)

The maze is generated locally using **Recursive Backtracking**.

### Step 1: Grid Initialization
- Create a 2D array of size `Width x Height` filled with **Walls (1)**.

### Step 2: Path Carving
1. Pick `(1, 1)` as the entry point and add it to a **Stack**.
2. Look for unvisited neighbors **2 cells away**.
3. Randomly pick one, remove the wall between them (set to `0`), and move to the neighbor.
4. If no neighbors exist, pop the stack to backtrack.
5. Repeat until the stack is empty.

---

## 🧠 Pathfinding Algorithms

| Algorithm | Method | Key Feature |
| :--- | :--- | :--- |
| **BFS** | Queue (FIFO) | Finds the shortest path. |
| **DFS** | Stack (LIFO) | Fast but often finds winding paths. |

---

## 🎮 How to Play
- **Arrows:** Move player.
- **'A':** Activate Auto-Solver.
- **'S':** Toggle Solution path visibility (after solving).
