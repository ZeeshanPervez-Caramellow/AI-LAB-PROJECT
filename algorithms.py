"""
Pathfinding algorithms: A*, BFS, DFS
"""

import heapq
from collections import deque
from config import GRID, WALL, COST, DIRS
from utils import idx, from_idx, inbounds, build_path

def astar(grid, start, end):
    """
    A* Pathfinding Algorithm (optimal for heuristic-based search).
    
    Uses Manhattan distance heuristic to guide search toward goal.
    Combines actual cost (g) with heuristic estimate (h) to explore 
    most promising paths first.
    
    Returns: (path, explored_cells, total_cost)
    """
    sx, sy = start
    ex, ey = end
    si, ei = idx(sx, sy), idx(ex, ey)
    
    g = [float('inf')] * (GRID * GRID)
    g[si] = 0
    parent = [-1] * (GRID * GRID)
    closed = [False] * (GRID * GRID)
    explored = []
    
    h = lambda x, y: abs(x - ex) + abs(y - ey)  # Manhattan distance
    heap = [(h(sx, sy), si)]
    
    while heap:
        _, ci = heapq.heappop(heap)
        if closed[ci]:
            continue
        closed[ci] = True
        explored.append(from_idx(ci))
        cx, cy = from_idx(ci)
        
        if ci == ei:
            return build_path(parent, ci), explored, g[ci]
        
        for dx, dy in DIRS:
            nx, ny = cx+dx, cy+dy
            if not inbounds(nx, ny):
                continue
            ni = idx(nx, ny)
            if grid[ny][nx] == WALL or closed[ni]:
                continue
            
            ng = g[ci] + COST.get(grid[ny][nx], 1)
            if ng < g[ni]:
                g[ni] = ng
                parent[ni] = ci
                heapq.heappush(heap, (ng + h(nx, ny), ni))
    
    return None, explored, 0

def bfs(grid, start, end):
    """
    Breadth-First Search (explores by distance, cost-agnostic).
    
    Explores all neighbors at current distance before moving to next distance.
    Guarantees shortest path in unweighted graphs but ignores terrain costs.
    Uses FIFO queue for exploration order.
    
    Returns: (path, explored_cells, total_cost)
    """
    sx, sy = start
    ex, ey = end
    si, ei = idx(sx, sy), idx(ex, ey)
    
    visited = [False] * (GRID * GRID)
    parent = [-1] * (GRID * GRID)
    cost = [0.0] * (GRID * GRID)
    queue = deque([si])
    visited[si] = True
    explored = []
    
    while queue:
        ci = queue.popleft()
        explored.append(from_idx(ci))
        
        if ci == ei:
            return build_path(parent, ci), explored, cost[ci]
        
        cx, cy = from_idx(ci)
        for dx, dy in DIRS:
            nx, ny = cx+dx, cy+dy
            if not inbounds(nx, ny):
                continue
            ni = idx(nx, ny)
            if grid[ny][nx] == WALL or visited[ni]:
                continue
            
            visited[ni] = True
            parent[ni] = ci
            cost[ni] = cost[ci] + COST.get(grid[ny][nx], 1)
            queue.append(ni)
    
    return None, explored, 0

def dfs(grid, start, end):
    """
    Depth-First Search (explores deeply before backtracking).
    
    Uses LIFO stack to explore as far as possible along each branch
    before backtracking. Cost-agnostic like BFS, explores in depth order.
    Often finds paths faster but not necessarily optimal.
    
    Returns: (path, explored_cells, total_cost)
    """
    sx, sy = start
    ex, ey = end
    si, ei = idx(sx, sy), idx(ex, ey)
    
    visited = [False] * (GRID * GRID)
    parent = [-1] * (GRID * GRID)
    cost = [0.0] * (GRID * GRID)
    stack = [si]
    explored = []
    
    while stack:
        ci = stack.pop()
        if visited[ci]:
            continue
        visited[ci] = True
        explored.append(from_idx(ci))
        
        if ci == ei:
            return build_path(parent, ci), explored, cost[ci]
        
        cx, cy = from_idx(ci)
        for dx, dy in DIRS:
            nx, ny = cx+dx, cy+dy
            if not inbounds(nx, ny):
                continue
            ni = idx(nx, ny)
            if grid[ny][nx] == WALL or visited[ni]:
                continue
            
            parent[ni] = ci
            cost[ni] = cost[ci] + COST.get(grid[ny][nx], 1)
            stack.append(ni)
    
    return None, explored, 0
