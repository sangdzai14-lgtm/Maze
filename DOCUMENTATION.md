# Technical Documentation: Maze Pro Developer Edition

This document provides a comprehensive technical overview of the Maze Application architecture and algorithms.

---

## 1. Project Architecture
The project follows a modular design pattern:
- **`maze.py`**: The Model. Handles data structures and local generation logic.
- **`solver.py`**: The Logic. Implements BFS and DFS.
- **`visualizer.py`**: The View. Manages Pygame rendering and interaction.
- **`main.py`**: The Controller. Orchestrates the application flow.

---

## 2. Local Maze Generation (Recursive Backtracking)
The maze is generated using the **Recursive Backtracking** algorithm.
### Logic:
1. Start at (1,1).
2. Randomly select an unvisited neighbor 2 cells away.
3. Remove the wall between the current cell and the neighbor.
4. Move to that neighbor and repeat using a Stack.
5. Backtrack when no unvisited neighbors remain.

---

## 3. Pathfinding Algorithms

### A. Breadth-First Search (BFS)
- **Structure:** Queue (FIFO).
- **Behavior:** Explores layer by layer.
- **Guarantee:** Finds the **shortest path**.

### B. Depth-First Search (DFS)
- **Structure:** Stack (LIFO).
- **Behavior:** Explores as deep as possible before backtracking.
- **Guarantee:** Finds a path, but not necessarily the shortest.

---

## 4. Pygame Interaction Logic
- **Game Loop:** 60 FPS for smooth movement.
- **Collision Detection:** Checks `grid[row][col] == 0` before player movement.
- **Overlay Rendering:** Semi-transparent Victory screen using `set_alpha()`.
