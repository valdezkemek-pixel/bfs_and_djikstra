# / Imports
import tkinter as tk
from tkinter import filedialog, messagebox
from collections import deque
import heapq
import time

try:
    from PIL import Image, ImageTk
    PILLOW = True
except ImportError:
    PILLOW = False

# / Grid settings
ROWS = 20
COLS = 30
CELL_SIZE = 25
MAX_ROWS = 80
MAX_COLS = 100
START = (0, 0)
GOAL = (ROWS - 1, COLS - 1)


# / Grid matrix
grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]




# / Obstacle functions
def block_cell(row, col):
    if 0 <= row < ROWS and 0 <= col < COLS:
        grid[row][col] = 1


def unblock_cell(row, col):
    if 0 <= row < ROWS and 0 <= col < COLS:
        grid[row][col] = 0


def block_row_range(row, col_start, col_end):
    if not 0 <= row < ROWS:
        raise ValueError("La ligne est hors de la grille.")
    first = max(0, min(col_start, col_end))
    last = min(COLS - 1, max(col_start, col_end))
    for col in range(first, last + 1):
        block_cell(row, col)


def block_col_range(col, row_start, row_end):
    if not 0 <= col < COLS:
        raise ValueError("La colonne est hors de la grille.")
    first = max(0, min(row_start, row_end))
    last = min(ROWS - 1, max(row_start, row_end))
    for row in range(first, last + 1):
        block_cell(row, col)


def block_rectangle(row_start, row_end, col_start, col_end):
    r1, r2 = sorted((row_start, row_end))
    c1, c2 = sorted((col_start, col_end))
    if r2 < 0 or r1 >= ROWS or c2 < 0 or c1 >= COLS:
        return
    for row in range(max(0, r1), min(ROWS - 1, r2) + 1):
        for col in range(max(0, c1), min(COLS - 1, c2) + 1):
            block_cell(row, col)


def clear_obstacles():
    for row in range(ROWS):
        for col in range(COLS):
            grid[row][col] = 0




# / Pathfinding algorithms
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def get_neighbours(cell):
    row, col = cell
    result = []
    for dr, dc in DIRECTIONS:
        nr, nc = row + dr, col + dc
        if (0 <= nr < ROWS and 0 <= nc < COLS
                and grid[nr][nc] == 0):
            result.append((nr, nc))
    return result


def reconstruct_path(parent, goal):
    if goal not in parent:
        return None
    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()
    return path


def bfs(start, goal):
    if grid[start[0]][start[1]] or grid[goal[0]][goal[1]]:
        return None, 0
    queue = deque([start])
    parent = {start: None}
    explored = 0

    while queue:
        current = queue.popleft()
        explored += 1
        if current == goal:
            return reconstruct_path(parent, goal), explored
        for nxt in get_neighbours(current):
            if nxt not in parent:
                parent[nxt] = current
                queue.append(nxt)
    return None, explored


def dijkstra(start, goal):
    if grid[start[0]][start[1]] or grid[goal[0]][goal[1]]:
        return None, 0
    distance = {start: 0}
    parent = {start: None}
    heap = [(0, start)]
    explored = 0

    while heap:
        dist, current = heapq.heappop(heap)
        if dist != distance.get(current):
            continue
        explored += 1
        if current == goal:
            return reconstruct_path(parent, goal), explored
        for nxt in get_neighbours(current):
            new_dist = dist + 1
            if new_dist < distance.get(nxt, float("inf")):
                distance[nxt] = new_dist
                parent[nxt] = current
                heapq.heappush(heap, (new_dist, nxt))
    return None, explored




# / Tkinter window
root = tk.Tk()
root.title("Pathfinding sur grille — BFS et Dijkstra")

canvas_frame = tk.Frame(root)
canvas_frame.grid(row=4, column=0, columnspan=5, sticky="nsew", padx=8, pady=8)
canvas = tk.Canvas(
    canvas_frame, width=min(COLS * CELL_SIZE, 900),
    height=min(ROWS * CELL_SIZE, 600), background="white"
)
horizontal_scroll = tk.Scrollbar(canvas_frame, orient="horizontal", command=canvas.xview)
vertical_scroll = tk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
canvas.configure(
    scrollregion=(0, 0, COLS * CELL_SIZE, ROWS * CELL_SIZE),
    xscrollcommand=horizontal_scroll.set,
    yscrollcommand=vertical_scroll.set
)
canvas.grid(row=0, column=0, sticky="nsew")
vertical_scroll.grid(row=0, column=1, sticky="ns")
horizontal_scroll.grid(row=1, column=0, sticky="ew")
canvas_frame.grid_rowconfigure(0, weight=1)
canvas_frame.grid_columnconfigure(0, weight=1)
root.grid_rowconfigure(4, weight=1)
root.grid_columnconfigure(0, weight=1)

status = tk.StringVar(
    value="Charge une image, puis définis les obstacles avec les commandes."
)
tk.Label(root, textvariable=status, anchor="w", wraplength=900).grid(
    row=5, column=0, columnspan=4, sticky="we", padx=8
)

background_photo = None
path_found = None


# / Grid visualization
def draw_grid():
    canvas.delete("all")
    if background_photo is not None:
        canvas.create_image(0, 0, image=background_photo, anchor="nw")


    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col] == 1:
                x1, y1 = col * CELL_SIZE, row * CELL_SIZE
                x2, y2 = x1 + CELL_SIZE, y1 + CELL_SIZE
                canvas.create_rectangle(
                    x1, y1, x2, y2, fill="red",
                    stipple="gray50", outline=""
                )


    if path_found:
        for row, col in path_found:
            x1, y1 = col * CELL_SIZE, row * CELL_SIZE
            x2, y2 = x1 + CELL_SIZE, y1 + CELL_SIZE
            canvas.create_rectangle(
                x1 + 3, y1 + 3, x2 - 3, y2 - 3,
                fill="lime green", stipple="gray50", outline=""
            )


    for row in range(ROWS + 1):
        y = row * CELL_SIZE
        canvas.create_line(0, y, COLS * CELL_SIZE, y, fill="black")
    for col in range(COLS + 1):
        x = col * CELL_SIZE
        canvas.create_line(x, 0, x, ROWS * CELL_SIZE, fill="black")


    sr, sc = START
    gr, gc = GOAL
    canvas.create_oval(
        sc * CELL_SIZE + 4, sr * CELL_SIZE + 4,
        (sc + 1) * CELL_SIZE - 4, (sr + 1) * CELL_SIZE - 4,
        fill="blue", outline="white"
    )
    canvas.create_oval(
        gc * CELL_SIZE + 4, gr * CELL_SIZE + 4,
        (gc + 1) * CELL_SIZE - 4, (gr + 1) * CELL_SIZE - 4,
        fill="orange", outline="white"
    )


# / Image loading
def load_image():
    global background_photo, image_filename
    filename = filedialog.askopenfilename(
        title="Choisir une image",
        filetypes=[("Images", "*.png *.gif *.jpg *.jpeg *.bmp")]
    )
    if not filename:
        return
    image_filename = filename
    try:
        if PILLOW:
            image = Image.open(filename).convert("RGB")
            image = image.resize((COLS * CELL_SIZE, ROWS * CELL_SIZE))
            background_photo = ImageTk.PhotoImage(image)
        else:
            if filename.lower().endswith((".jpg", ".jpeg", ".bmp")):
                messagebox.showerror(
                    "Pillow nécessaire",
                    "Pour ouvrir JPG/JPEG/BMP, lance : pip install pillow"
                )
                return
            image = tk.PhotoImage(file=filename)

            background_photo = image
        draw_grid()
        status.set(
            "Image chargée. Repère visuellement les obstacles et saisis leurs coordonnées."
        )
    except Exception as error:
        messagebox.showerror("Erreur image", str(error))


# / Algorithm execution
def run_algorithm(name):
    global path_found
    start_time = time.perf_counter()
    if name == "BFS":
        path_found, explored = bfs(START, GOAL)
    else:
        path_found, explored = dijkstra(START, GOAL)
    elapsed = (time.perf_counter() - start_time) * 1000
    draw_grid()
    if path_found is None:
        status.set(
            f"{name} : aucun chemin trouvé ; {explored} cases explorées ; {elapsed:.3f} ms."
        )
    else:
        status.set(
            f"{name} : {len(path_found)-1} déplacements ; "
            f"{explored} cases explorées ; {elapsed:.3f} ms."
        )


# / Keyboard obstacle commands
def apply_command():
    global path_found
    command = command_entry.get().strip().lower()
    parts = command.replace(",", " ").split()

    try:






        if len(parts) == 3 and parts[0] == "cell":
            block_cell(int(parts[1]), int(parts[2]))
        elif len(parts) == 4 and parts[0] == "row":
            block_row_range(int(parts[1]), int(parts[2]), int(parts[3]))
        elif len(parts) == 4 and parts[0] == "col":
            block_col_range(int(parts[1]), int(parts[2]), int(parts[3]))
        elif len(parts) == 5 and parts[0] == "rect":
            block_rectangle(
                int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4])
            )
        elif command == "clear":
            clear_obstacles()
        else:
            raise ValueError(
                "Commande inconnue. Exemples : cell 3 4 | row 5 3 12 | "
                "col 8 2 15 | rect 4 8 10 14 | clear"
            )

        path_found = None
        draw_grid()
        status.set("Commande appliquée : " + command)
        command_entry.delete(0, tk.END)
    except ValueError as error:
        messagebox.showerror("Commande incorrecte", str(error))


# / Mouse interaction
def click_cell(event):
    global path_found
    global START, GOAL, selection_mode
    row = int(canvas.canvasy(event.y) // CELL_SIZE)
    col = int(canvas.canvasx(event.x) // CELL_SIZE)
    if 0 <= row < ROWS and 0 <= col < COLS:
        if selection_mode == "Start":
            if grid[row][col] == 1 or (row, col) == GOAL:
                status.set("Choose a free cell different from the goal.")
                return
            START = (row, col)
            start_row_var.set(row)
            start_col_var.set(col)
            selection_mode = None
            status.set(f"Start changed to {START}.")
        elif selection_mode == "Goal":
            if grid[row][col] == 1 or (row, col) == START:
                status.set("Choose a free cell different from the start.")
                return
            GOAL = (row, col)
            goal_row_var.set(row)
            goal_col_var.set(col)
            selection_mode = None
            status.set(f"Goal changed to {GOAL}.")
        else:
            if (row, col) in (START, GOAL):
                status.set("Start and goal cells cannot be obstacles.")
                return
            grid[row][col] = 1 - grid[row][col]
            status.set(f"Cell ({row}, {col}) changed.")
        path_found = None
        draw_grid()



# / Grid dimensions and positions
rows_var = tk.IntVar(value=ROWS)
cols_var = tk.IntVar(value=COLS)
start_row_var = tk.IntVar(value=START[0])
start_col_var = tk.IntVar(value=START[1])
goal_row_var = tk.IntVar(value=GOAL[0])
goal_col_var = tk.IntVar(value=GOAL[1])


# / Grid resizing
def apply_grid_size():
    global ROWS, COLS, grid, START, GOAL, path_found, background_photo
    try:
        new_rows, new_cols = int(rows_var.get()), int(cols_var.get())
        if not 2 <= new_rows <= MAX_ROWS or not 2 <= new_cols <= MAX_COLS:
            raise ValueError(f"Choose 2-{MAX_ROWS} rows and 2-{MAX_COLS} columns.")
    except ValueError as error:
        messagebox.showerror("Invalid grid size", str(error))
        return
    if new_rows == ROWS and new_cols == COLS:
        return
    if any(cell == 1 for line in grid for cell in line):
        if not messagebox.askyesno("Reset grid", "Changing dimensions removes current obstacles. Continue?"):
            rows_var.set(ROWS)
            cols_var.set(COLS)
            return
    ROWS, COLS = new_rows, new_cols

    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    START, GOAL = (0, 0), (ROWS - 1, COLS - 1)
    start_row_var.set(START[0])
    start_col_var.set(START[1])
    goal_row_var.set(GOAL[0])
    goal_col_var.set(GOAL[1])
    path_found = None
    canvas.configure(width=min(COLS * CELL_SIZE, 900), height=min(ROWS * CELL_SIZE, 600),
                     scrollregion=(0, 0, COLS * CELL_SIZE, ROWS * CELL_SIZE))
    if image_filename and PILLOW:
        image = Image.open(image_filename).convert("RGB")
        image = image.resize((COLS * CELL_SIZE, ROWS * CELL_SIZE))
        background_photo = ImageTk.PhotoImage(image)
    draw_grid()
    status.set(f"Grid updated: {ROWS} rows x {COLS} columns. Start and goal were reset.")


# / Start and goal selection
def apply_positions():
    global START, GOAL, path_found
    try:
        new_start = (int(start_row_var.get()), int(start_col_var.get()))
        new_goal = (int(goal_row_var.get()), int(goal_col_var.get()))
        for label, point in (("Start", new_start), ("Goal", new_goal)):
            r, c = point
            if not (0 <= r < ROWS and 0 <= c < COLS):
                raise ValueError(f"{label} coordinates are outside the grid.")
            if grid[r][c] == 1:
                raise ValueError(f"{label} cannot be placed on an obstacle.")
        if new_start == new_goal:
            raise ValueError("Start and goal must be different cells.")
        START, GOAL = new_start, new_goal
        path_found = None
        draw_grid()
        status.set(f"Start: {START} | Goal: {GOAL}")
    except ValueError as error:
        messagebox.showerror("Invalid positions", str(error))


# / Mouse position selection
def choose_position(mode):
    global selection_mode
    selection_mode = mode
    status.set(f"Click a cell to choose the {mode.lower()} position.")


tk.Label(root, text="Rows:").grid(row=0, column=0, sticky="e", padx=4)
tk.Spinbox(root, from_=2, to=MAX_ROWS, width=5, textvariable=rows_var).grid(row=0, column=1, sticky="w")
tk.Label(root, text="Columns:").grid(row=0, column=2, sticky="e", padx=4)
tk.Spinbox(root, from_=2, to=MAX_COLS, width=5, textvariable=cols_var).grid(row=0, column=3, sticky="w")
tk.Button(root, text="Apply grid size", command=apply_grid_size).grid(row=0, column=4, padx=4)

tk.Label(root, text="Start row / col:").grid(row=1, column=0, sticky="e", padx=4)
tk.Spinbox(root, from_=0, to=MAX_ROWS-1, width=5, textvariable=start_row_var).grid(row=1, column=1, sticky="w")
tk.Spinbox(root, from_=0, to=MAX_COLS-1, width=5, textvariable=start_col_var).grid(row=1, column=2, sticky="w")
tk.Label(root, text="Goal row / col:").grid(row=1, column=3, sticky="e", padx=4)
tk.Spinbox(root, from_=0, to=MAX_ROWS-1, width=5, textvariable=goal_row_var).grid(row=1, column=4, sticky="w")
tk.Spinbox(root, from_=0, to=MAX_COLS-1, width=5, textvariable=goal_col_var).grid(row=1, column=5, sticky="w")
tk.Button(root, text="Apply positions", command=apply_positions).grid(row=1, column=6, padx=4)
tk.Button(root, text="Pick start", command=lambda: choose_position("Start")).grid(row=2, column=0, padx=4)
tk.Button(root, text="Pick goal", command=lambda: choose_position("Goal")).grid(row=2, column=1, padx=4)

tk.Button(root, text="Charger une image", command=load_image).grid(
    row=6, column=0, padx=4, pady=5
)
tk.Button(root, text="Lancer BFS", command=lambda: run_algorithm("BFS")).grid(
    row=6, column=1, padx=4, pady=5
)
tk.Button(root, text="Lancer Dijkstra",
          command=lambda: run_algorithm("Dijkstra")).grid(
    row=6, column=2, padx=4, pady=5
)
tk.Button(root, text="Effacer obstacles", command=lambda: apply_clear()).grid(
    row=6, column=3, padx=4, pady=5
)

# / Clear obstacles
def apply_clear():
    global path_found
    clear_obstacles()
    path_found = None
    draw_grid()
    status.set("Tous les obstacles ont été effacés.")

tk.Label(root, text="Commande :").grid(row=7, column=0, sticky="e", padx=4)
command_entry = tk.Entry(root, width=48)
command_entry.grid(row=7, column=1, columnspan=2, sticky="we", padx=4)
command_entry.bind("<Return>", lambda event: apply_command())
tk.Button(root, text="Appliquer", command=apply_command).grid(
    row=7, column=3, padx=4, pady=5
)

# / Help text and launch
help_text = (
    "Commandes : cell ligne colonne | row ligne col_debut col_fin | "
    "col colonne ligne_debut ligne_fin | rect ligne1 ligne2 col1 col2 | clear. "
    "Indices à partir de 0, bornes inclusives."
)
tk.Label(root, text=help_text, wraplength=900, justify="left").grid(
    row=9, column=0, columnspan=4, sticky="w", padx=8, pady=4
)

canvas.bind("<Button-1>", click_cell)
draw_grid()
root.mainloop()
