"""
Maze generation and terrain creation
"""

import numpy as np
import random
from config import GRID, EMPTY, WALL, MUD, WATER, ICE

def generate_map(state):
    """
    Generate a new 30×30 maze with random terrain.
    
    Process:
    1. Creates empty grid
    2. Scatters wall clusters (smaller, fewer)
    3. Scatters terrain patches: mud, water, ice
    4. Clears start and end zones
    5. Updates state with new grid and resets paths/explored data
    """
    grid = np.zeros((GRID, GRID), dtype=int)
    
    # Walls — fewer, smaller clusters
    for _ in range(30):
        x, y = random.randint(0, GRID-1), random.randint(0, GRID-1)
        w, h = random.randint(1, 4), random.randint(1, 4)
        for dy in range(h):
            for dx in range(w):
                nx, ny = x+dx, y+dy
                if 0 <= nx < GRID and 0 <= ny < GRID:
                    grid[ny][nx] = WALL
    
    # Terrain patches
    for terrain, count, size in [(MUD, 15, 4), (WATER, 10, 4), (ICE, 12, 3)]:
        for _ in range(count):
            x, y = random.randint(0, GRID-3), random.randint(0, GRID-3)
            s = random.randint(1, size)
            for dy in range(s):
                for dx in range(s):
                    nx, ny = x+dx, y+dy
                    if 0 <= nx < GRID and 0 <= ny < GRID and grid[ny][nx] == EMPTY:
                        grid[ny][nx] = terrain
    
    # Clear start & end zones
    sx, sy = state["start"]
    ex, ey = state["end"]
    for dy in range(-1, 2):
        for dx in range(-1, 2):
            if 0 <= sx+dx < GRID and 0 <= sy+dy < GRID:
                grid[sy+dy][sx+dx] = EMPTY
            if 0 <= ex+dx < GRID and 0 <= ey+dy < GRID:
                grid[ey+dy][ex+dx] = EMPTY
    
    state["grid"] = grid
    state["paths"] = {}
    state["explored"] = {}
    state["traffic"] = np.zeros((GRID, GRID), dtype=float)
    state["log"].append("New 30×30 map generated.")
