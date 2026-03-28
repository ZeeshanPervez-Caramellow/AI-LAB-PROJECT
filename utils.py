"""
Utility functions for pathfinding algorithms and grid manipulation
"""

from config import GRID

def idx(x, y):
    """Convert 2D (x, y) coordinates to 1D index."""
    return y * GRID + x

def from_idx(i):
    """Convert 1D index to 2D (x, y) coordinates."""
    return i % GRID, i // GRID

def inbounds(x, y):
    """Check if coordinates are within grid bounds."""
    return 0 <= x < GRID and 0 <= y < GRID

def build_path(parent, end_i):
    """
    Reconstruct path from parent links.
    Traces back from end_i through parent array to build complete path.
    """
    path = []
    cur = end_i
    while cur != -1:
        path.append(from_idx(cur))
        cur = parent[cur]
    return list(reversed(path))