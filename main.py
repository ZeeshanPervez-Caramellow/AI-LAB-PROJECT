"""
Maze Pathfinder — Main Entry Point
Interactive visualization of pathfinding algorithms on a 30×30 grid.
Algorithms: A*, BFS, DFS
Terrain: Wall, Mud (×3), Water (×5), Ice (×2)
"""

import numpy as np
import matplotlib.pyplot as plt

from config import GRID, EMPTY
from maze import generate_map
from ui import create_ui, draw

def main():
    """
    Initialize and run the Maze Pathfinder application.
    
    Process:
    1. Create application state dictionary
    2. Generate initial map
    3. Create UI and visualization
    4. Show interactive window
    """
    
    # ── Application State ──
    state = {
        "grid": None,
        "start": (1, 1),
        "end": (28, 28),
        "algo": "astar",  # Current algorithm: "astar" | "bfs" | "dfs" | "all"
        "paths": {},   # {algo_name: (path, cost)}
        "explored": {},   # {algo_name: [explored_cells]}
        "traffic": None,   # Heatmap of path usage
        "log": [],  # Message log
        "edit_mode": None,   # None | 'start' | 'end' | 'wall'
    }
    
    # Generate initial map
    generate_map(state)
    state["log"].append("Welcome! Press 'Find Path' or 'Compare All'.")
    state["log"].append("Terrain: Mud ×3 | Water ×5 | Ice ×2")
    
    # Create UI
    fig, ax_maze, ax_info, btns = create_ui(state)
    
    # Initial draw
    draw(fig, ax_maze, ax_info, state)
    
    # Show window
    plt.show()

if __name__ == "__main__":
    main()
