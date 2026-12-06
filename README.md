# Shortest-Path Algorithms on a Grid: BFS and Dijkstra

This project provides an interactive grid application for testing and comparing **Breadth-First Search (BFS)** and **Dijkstra's algorithm**. The application is written in Python and uses Tkinter for its graphical interface.

## 1. Project overview

The program represents an environment as a two-dimensional grid. Each cell has one of two values:

- `0`: free cell that can be crossed;
- `1`: obstacle that cannot be crossed.

The objective is to find a path from a **start cell** to a **goal cell** while avoiding obstacles. Movement is allowed in four directions: up, down, left and right. Every move has a cost of `1`.

Because all moves have the same cost, BFS and Dijkstra should find paths with the same minimum number of moves whenever a path exists. The exact path may differ because the algorithms can explore cells in a different order.

## 2. Requirements

- Python 3
- Tkinter (usually included with standard Python installations)
- Pillow (optional, recommended for loading and resizing JPG, JPEG and BMP images)

Install Pillow with:

```bash
pip install pillow
```

The application can also load PNG and GIF images without Pillow. Pillow is required for JPG, JPEG and BMP support and for automatically resizing a loaded image when the grid dimensions change.

## 3. Run the application

1. Download or clone the project files.
2. Open a terminal in the project folder.
3. Run:

```bash
python pathfinding_grid_interactive.py
```

Depending on your installation, you may need to use `python3` instead of `python`.

## 4. Using the interface

### Grid dimensions

At the top of the window, choose the number of rows and columns, then click **Apply grid size**.

- Minimum size: 2 rows and 2 columns.
- Maximum size: 80 rows and 100 columns.
- Changing the dimensions creates a new empty grid and resets the start and goal positions to opposite corners.
- If obstacles already exist, the application asks for confirmation before removing them.

### Start and goal positions

You can set the start and goal using the coordinate fields and **Apply positions**. You can also click **Pick start** or **Pick goal**, then select a cell in the grid.

Coordinates start at `0`. For example, `3 4` refers to row 3 and column 4. The start and goal must be different free cells.

### Obstacles

Click a cell in the grid to switch it between free and blocked. You can also enter one of the commands below.

| Command | Meaning | Example |
|---|---|---|
| `cell row column` | Block one cell | `cell 3 4` |
| `row row col_start col_end` | Block a range of cells on one row | `row 5 3 12` |
| `col column row_start row_end` | Block a range of cells in one column | `col 8 2 15` |
| `rect row1 row2 col1 col2` | Block a rectangular area | `rect 4 8 10 14` |
| `clear` | Remove all obstacles | `clear` |

The range limits are inclusive. For example, `row 5 3 12` blocks the cells from column 3 through column 12 on row 5. All coordinates use zero-based indexing.

The **Effacer obstacles** button also removes all obstacles.

### Load a background image

Click **Charger une image** to select a PNG, GIF, JPG, JPEG or BMP image. The image is displayed behind the grid to help you represent an environment visually.

**Important:** loading an image does not automatically detect walls or obstacles. You must identify the blocked areas yourself, using mouse clicks or the obstacle commands.

### Run the algorithms

- Click **Lancer BFS** to run Breadth-First Search.
- Click **Lancer Dijkstra** to run Dijkstra's algorithm.

The application displays the discovered path and reports:

- the number of moves in the path;
- the number of explored cells;
- the execution time in milliseconds.

If no valid path exists, the application displays a message indicating that no path was found.

## 5. Visual representation

- **Blue circle:** start cell.
- **Orange circle:** goal cell.
- **Red cells:** obstacles.
- **Green cells:** cells belonging to the path found by the selected algorithm.

The grid can be scrolled horizontally and vertically when its dimensions exceed the visible area.

## 6. Algorithms

### Breadth-First Search (BFS)

BFS explores the grid level by level, using a queue. Since every move has the same cost, the first time BFS reaches the goal, it has found a path with the minimum number of moves.

### Dijkstra's algorithm

Dijkstra maintains the best known distance from the start to each reachable cell. It uses a priority queue to select the cell with the smallest current distance. In this project, each transition has a cost of `1`.

### Expected comparison

The grid is an unweighted graph because every movement has the same cost. Therefore, both algorithms are expected to return a shortest path with the same length when the goal is reachable. Their explored-cell counts and execution times can be different. These measurements depend on the grid configuration and the computer running the program.

## 7. Main implementation details

- The grid is stored as a two-dimensional Python list.
- `get_neighbours()` returns the valid adjacent free cells.
- `bfs()` implements Breadth-First Search with a queue.
- `dijkstra()` implements Dijkstra's algorithm with a priority queue (`heapq`).
- `reconstruct_path()` rebuilds the path using parent information stored during the search.
- Tkinter displays the grid, receives user input and shows the algorithm results.

## 8. Project structure

```text
project-folder/
├── pathfinding_grid_interactive.py
└── README.md
```

## 9. Notes and limitations

- The program uses four-directional movement only; diagonal movement is not implemented.
- Every move has a cost of `1`. The current implementation is not designed for terrain with different movement costs.
- The background image is a visual reference, not an automatically processed map.
- The reported execution time is a measurement for one run and may vary between runs.
- The explored-cell count is useful for comparing runs, but it should be interpreted together with the grid layout and the algorithms' stopping conditions.

## 10. Purpose

This application supports an experimental comparison of BFS and Dijkstra on grid-based pathfinding problems. By changing the grid size, start and goal positions, and obstacle layout, users can observe how the two algorithms behave under different conditions.
