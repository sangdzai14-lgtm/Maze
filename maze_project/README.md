# Python Maze Solver Project

## 1. Project Overview

This project presents a Python maze solver designed for educational use.
It combines algorithmic thinking with simple graphical rendering. The
project demonstrates how a maze can be generated, solved using breadth-
first search (BFS), and visualized with Pygame.

## 2. Objectives

The primary objectives are:

- to understand maze data structures,
- to implement BFS as a shortest-path algorithm,
- to record and reconstruct the search path,
- to animate the algorithm in real time,
- and to present the solution in a clear technical report style.

## 3. Folder Structure

```
maze_project/
│
├── main.py
├── maze.py
├── solver.py
├── visualizer.py
├── config.py
├── README.md
│
├── assets/
│   └── maze.txt
│
└── tests/
```

- `main.py`: program entry point and integration coordinator.
- `maze.py`: maze creation, file loading, and grid representation.
- `solver.py`: BFS implementation and path reconstruction.
- `visualizer.py`: Pygame rendering and BFS animation.
- `config.py`: application constants and visualization settings.
- `assets/`: maze input data and future assets.
- `tests/`: placeholder for unit and integration tests.

## 4. Installation

Follow these steps to run the project:

1. Install Python 3.12.
2. Open a terminal in the `maze_project` folder.
3. Optionally create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment:

- Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

- macOS/Linux:

```bash
source .venv/bin/activate
```

5. Install the required dependency:

```bash
pip install pygame
```

## 5. Dependencies

This project depends on:

- `Python 3.12`
- `pygame` for display rendering and event management

Standard Python libraries such as `collections` and `typing` are also used.

## 6. Maze Generation

The maze is stored as a 2D matrix, where each element is either:

- `0`: open path
- `1`: wall

Maze generation begins with a grid filled with walls. A randomized
carving algorithm then opens passages by moving in steps of two cells.
This creates a simple labyrinth with solid walls separating walkable
cells.

## 7. BFS Algorithm

Breadth-first search explores the maze layer by layer using a FIFO queue.
Each node is visited in order of increasing distance from the start.

Key BFS operations:

- Add the start cell to the queue.
- Mark the start cell as visited.
- Remove a cell from the queue and explore its neighbors.
- Add unvisited walkable neighbors to the queue.
- Stop when the end cell is reached.

Because BFS expands in waves, it returns the shortest path in an
unweighted grid.

## 8. Path Reconstruction

BFS records the parent of each visited node in a dictionary:

- key: current position
- value: the previous position that discovered it

Once the end cell is reached, the algorithm reconstructs the path by
following parent pointers backward from the end to the start. The final
list is reversed so it describes the route from start to end.

## 9. Visualization

The visualization uses Pygame to render each maze cell as a square.
Colors represent different states:

- Start: Green
- End: Red
- Visited nodes: Yellow
- Final path: Blue
- Walls: Black
- Empty cells: White

The animation displays BFS exploration step by step. After the search
finishes, the shortest path is drawn clearly on top of the maze.

## 10. Performance Measurement

This project does not include automated benchmarks, but performance is
conceptually measured by the number of cells explored.

- Maze generation examines each cell once.
- BFS explores each walkable cell at most once.
- Visualization cost depends on the number of frames rendered.

To measure performance manually, increase maze size and observe the
runtime and animation speed.

## 11. Complexity Analysis

- Maze Generation:
  - Time: O(rows * cols)
  - Space: O(rows * cols)
- BFS Search:
  - Time: O(rows * cols)
  - Space: O(rows * cols)

These complexities arise because the algorithm may examine every cell
in the grid and store a constant amount of information for each cell.

## 12. Screenshots Placeholder

Replace these placeholders with real screenshots after running the project:

- `screenshot_bfs_start.png`
- `screenshot_bfs_visited.png`
- `screenshot_final_path.png`

## 13. Future Improvements

Potential extensions for this project include:

- additional maze generation algorithms,
- alternative solvers such as DFS or A*,
- keyboard controls for stepping through the algorithm,
- a graphical maze editor,
- a test suite in `tests/`.

## 14. References

- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009).
  *Introduction to Algorithms*.
- Pygame documentation: https://www.pygame.org/docs/
- BFS explanation: https://en.wikipedia.org/wiki/Breadth-first_search

## Project Workflow

```
[main.py] --> load maze --> [solver.py BFS] --> visited order + path --> [visualizer.py] --> render animation
```
