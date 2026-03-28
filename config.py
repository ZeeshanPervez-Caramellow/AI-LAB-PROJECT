"""
Configuration and Constants for Maze Pathfinder
"""

# ── Grid Configuration ──────────────────────────────
GRID = 30

# ── Terrain Types ────────────────────────────────────
EMPTY = 0
WALL = 1
MUD = 2
WATER = 3
ICE = 4

# ── Movement Costs ──────────────────────────────────
COST = {
    EMPTY: 1,
    MUD: 3,
    WATER: 5,
    ICE: 2,
    WALL: 999
}

# ── Terrain Colors (for visualization) ───────────────
TERRAIN_COLORS = [
    "#1a1a2e",   # 0 EMPTY  — deep navy
    "#0f0f0f",   # 1 WALL   — near black
    "#5c3d11",   # 2 MUD    — dark brown
    "#0d3b6e",   # 3 WATER  — deep blue
    "#2d1b69",   # 4 ICE    — deep purple
]

# ── Movement Directions (4-directional) ──────────────
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# ── Algorithm Color Scheme ───────────────────────────
ALGO_COLORS = {
    "astar": "#1e3a5f",   # blue tint
    "bfs":   "#3b1f0a",   # orange tint
    "dfs":   "#2d1b4e",   # purple tint
    "all":   "#1a2e1a",   # green tint
}

ALGO_HOVER = {
    "astar": "#1e4976",
    "bfs":   "#5c3010",
    "dfs":   "#3d2466",
    "all":   "#1f3d1f",
}

# ── Path Styles (for matplotlib plotting) ──────────────
PATH_STYLES = {
    "astar": {"color": "#60a5fa", "linewidth": 2.5, "label": "A*", "zorder": 7},
    "bfs":   {"color": "#fb923c", "linewidth": 2.5, "label": "BFS", "zorder": 6},
    "dfs":   {"color": "#c084fc", "linewidth": 2.5, "label": "DFS", "zorder": 5},
}

# ── Explored Cell Colors (RGBA) ─────────────────────
EXP_COLORS = {
    "astar": (0.38, 0.65, 0.98, 0.15),   # light blue, low alpha
    "bfs":   (0.98, 0.57, 0.24, 0.15),   # light orange, low alpha
    "dfs":   (0.76, 0.52, 0.98, 0.15),   # light purple, low alpha
}

# ── Algorithm Cycling ──────────────────────────────────
ALGO_CYCLE = ["astar", "bfs", "dfs", "all"]

ALGO_LABELS = {
    "astar": "A* Algorithm",
    "bfs":   "BFS",
    "dfs":   "DFS",
    "all":   "COMPARE ALL"
}

ALGO_TEXT = {
    "astar": "#60a5fa",
    "bfs":   "#fb923c",
    "dfs":   "#c084fc",
    "all":   "#4ade80"
}

# ── Button Labels ──────────────────────────────────────
BUTTON_LABELS = {
    "new_map":     "New Map",
    "find":        "Find Path",
    "switch_algo": "Algorithm",
    "all":         "Compare All",
    "set_start":   "Set Start",
    "set_end":     "Set End",
    "draw_wall":   "Draw Wall",
    "clear":       "Clear Paths",
    "save":        "Save"
}

# ── UI Colors ──────────────────────────────────────────
UI_COLORS = {
    "figure_bg":  "#0d1117",
    "maze_bg":    "#010409",
    "info_bg":    "#0d1117",
}

ALGO_TEXT = {
    "astar": "#60a5fa",
    "bfs":   "#fb923c",
    "dfs":   "#c084fc",
    "all":   "#4ade80",
}

ALGO_LABELS = {
    "astar": "Algo: A*  ▶",
    "bfs":   "Algo: BFS ▶",
    "dfs":   "Algo: DFS ▶",
    "all":   "Algo: ALL ▶",
}

ALGO_CYCLE = ["astar", "bfs", "dfs", "all"]

# ── Path Visualization Styles ───────────────────────
PATH_STYLES = {
    "astar": dict(color="#60a5fa", lw=2.8, ls="-",   zorder=6, label="A* path"),
    "bfs":   dict(color="#fb923c", lw=2.2, ls="--",  zorder=5, label="BFS path"),
    "dfs":   dict(color="#c084fc", lw=1.8, ls=":",   zorder=4, label="DFS path"),
}

# ── Explored Area Colors ────────────────────────────
EXP_COLORS = {
    "astar": (0.98, 0.80, 0.14, 0.12),
    "bfs":   (0.98, 0.57, 0.24, 0.12),
    "dfs":   (0.65, 0.54, 0.98, 0.12),
}

# ── UI Layout Configuration ─────────────────────────
UI_COLORS = {
    "maze_bg": "#1a1a2e",
    "info_bg": "#0d1117",
    "figure_bg": "#0d1117",
}

BUTTON_LABELS = {
    "new_map":    "New Map",
    "find":       "Find Path",
    "switch_algo": "Algo: A*  ▶",
    "all":        "Compare All",
    "set_start":  "Set Start",
    "set_end":    "Set End",
    "draw_wall":  "Draw Wall",
    "clear":      "Clear Paths",
    "save":       "Save PNG",
}
