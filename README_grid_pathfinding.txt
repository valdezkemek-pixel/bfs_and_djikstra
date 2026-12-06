# Grid Pathfinding — Tkinter

## Run it
```bash
python grid_pathfinding_tkinter.py
```

For JPG/JPEG/BMP background images, install Pillow:
```bash
pip install pillow
```
PNG/GIF support may work without Pillow.

## How to define obstacles in code
Coordinates start at zero. The range endpoints are inclusive.

```python
block_cell(3, 4)
block_row_range(5, 3, 12)        # row 5, columns 3 through 12
block_col_range(8, 2, 15)        # column 8, rows 2 through 15
block_rectangle(10, 13, 16, 20)  # rows 10-13 and columns 16-20
```

These example commands are near the top of the Python file. Uncomment the lines you want, then run the program. You can also click cells in the window to add/remove obstacles interactively.

## Important note about images
The image is resized to the grid's display area. The program does not automatically recognize walls or obstacles in the photo: you mark them manually by clicking cells or by using row/column commands. If the photo has perspective or irregular geometry, the grid must be aligned manually; automatic image recognition would be a separate, more advanced feature.

## Model assumptions
- Four-direction movement only (up/down/left/right).
- Every move costs 1.
- `0` means free cell; `1` means obstacle.
- BFS and Dijkstra should return the same shortest path length on this unweighted grid.
