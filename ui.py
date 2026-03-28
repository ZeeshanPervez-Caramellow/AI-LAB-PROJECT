"""
User Interface, Visualization, and Interactive Components
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.widgets import Button
from matplotlib.colors import ListedColormap
import time

from config import (
    GRID, EMPTY, WALL, TERRAIN_COLORS, PATH_STYLES, EXP_COLORS,
    ALGO_CYCLE, ALGO_LABELS, ALGO_COLORS, ALGO_HOVER, ALGO_TEXT,
    BUTTON_LABELS, UI_COLORS
)
from utils import inbounds
from algorithms import astar, bfs, dfs

def update_traffic(state, path):
    """
    Update traffic heatmap with path usage data.
    Increments traffic count on visited cells and normalizes.
    """
    if not path:
        return
    for x, y in path:
        state["traffic"][y][x] += 1
    mx = state["traffic"].max()
    if mx > 0:
        state["traffic"] /= mx

def run_algo(state, algo_name):
    """
    Execute specified pathfinding algorithm.
    
    Process:
    1. Select algorithm function (A*, BFS, or DFS)
    2. Run algorithm with timer
    3. Store results and explored cells
    4. Update traffic heatmap
    5. Log results with performance metrics
    
    Returns: True if path found, False otherwise
    """
    algo_fn = {"astar": astar, "bfs": bfs, "dfs": dfs}[algo_name]
    t0 = time.perf_counter()
    path, explored, cost = algo_fn(state["grid"], state["start"], state["end"])
    elapsed = (time.perf_counter() - t0) * 1000
    
    label = {"astar": "A*", "bfs": "BFS", "dfs": "DFS"}[algo_name]
    if path:
        state["paths"][algo_name] = (path, cost)
        state["explored"][algo_name] = explored
        update_traffic(state, path)
        msg = f"✓ {label}: {len(path)} steps | cost={cost:.1f} | explored={len(explored)} | {elapsed:.1f}ms"
        state["log"].append(msg)
        if len(state["log"]) > 8:
            state["log"] = state["log"][-8:]
        return True
    else:
        msg = f"✗ {label}: No path found ({elapsed:.1f}ms)"
        state["log"].append(msg)
        if len(state["log"]) > 8:
            state["log"] = state["log"][-8:]
        return False

def run_all(state):
    """
    Execute all three algorithms and compare results.
    
    Process:
    1. Clear previous results
    2. Run A*, BFS, DFS in sequence
    3. Report best path (by cost)
    4. Update log with comparison results
    """
    state["paths"] = {}
    state["explored"] = {}
    for name in ["astar", "bfs", "dfs"]:
        run_algo(state, name)
    
    best = min(
        ((k, v[1]) for k, v in state["paths"].items()),
        key=lambda x: x[1], default=None
    )
    if best:
        lbl = {"astar": "A*", "bfs": "BFS", "dfs": "DFS"}[best[0]]
        msg = f"★ Best path: {lbl} (cost={best[1]:.1f})"
        state["log"].append(msg)
        if len(state["log"]) > 8:
            state["log"] = state["log"][-8:]

def draw(fig, ax_maze, ax_info, state):
    """
    Render complete visualization: maze, paths, UI panel, info display.
    
    Components drawn:
    1. Terrain grid with colors
    2. Grid lines
    3. Traffic heatmap overlay
    4. Explored area overlays for each algorithm
    5. Path lines for each algorithm
    6. Start marker (green)
    7. End marker (red)
    8. Info panel with stats, controls info, terrain costs, log
    """
    # ── Maze Visualization ──
    ax_maze.clear()
    grid = state["grid"]
    cmap = ListedColormap(TERRAIN_COLORS)
    
    ax_maze.imshow(grid, cmap=cmap, vmin=0, vmax=4,
                   origin='upper', aspect='equal', interpolation='nearest')
    
    # Grid lines
    for i in range(GRID + 1):
        ax_maze.axhline(i - 0.5, color='#ffffff08', lw=0.3)
        ax_maze.axvline(i - 0.5, color='#ffffff08', lw=0.3)
    
    # Traffic heat overlay
    traffic = state["traffic"]
    if traffic is not None and traffic.max() > 0:
        heat = np.zeros((GRID, GRID, 4))
        heat[:, :, 0] = 0.98   # R
        heat[:, :, 1] = 0.75   # G
        heat[:, :, 2] = 0.14   # B
        heat[:, :, 3] = traffic * 0.55
        ax_maze.imshow(heat, origin='upper', aspect='equal',
                       interpolation='nearest', extent=[-0.5, GRID-0.5, GRID-0.5, -0.5])
    
    # Explored overlays
    for key, explored in state["explored"].items():
        if not explored:
            continue
        r, g, b, a = EXP_COLORS[key]
        for x, y in explored:
            ax_maze.add_patch(mpatches.Rectangle(
                (x - 0.5, y - 0.5), 1, 1,
                facecolor=(r, g, b, a), edgecolor='none'
            ))
    
    # Paths
    for key, (path, _) in state["paths"].items():
        xs = [p[0] for p in path]
        ys = [p[1] for p in path]
        style = PATH_STYLES[key]
        ax_maze.plot(xs, ys, **style)
    
    # Start marker (green)
    sx, sy = state["start"]
    ax_maze.add_patch(mpatches.FancyBboxPatch(
        (sx - 0.45, sy - 0.45), 0.9, 0.9,
        boxstyle="round,pad=0.05", facecolor="#16a34a", edgecolor="#4ade80", lw=1.5, zorder=10
    ))
    ax_maze.text(sx, sy, "S", ha='center', va='center',
                 color='white', fontsize=7, fontweight='bold', zorder=11)
    
    # End marker (red)
    ex, ey = state["end"]
    ax_maze.add_patch(mpatches.FancyBboxPatch(
        (ex - 0.45, ey - 0.45), 0.9, 0.9,
        boxstyle="round,pad=0.05", facecolor="#dc2626", edgecolor="#f87171", lw=1.5, zorder=10
    ))
    ax_maze.text(ex, ey, "E", ha='center', va='center',
                 color='white', fontsize=7, fontweight='bold', zorder=11)
    
    ax_maze.set_xlim(-0.5, GRID - 0.5)
    ax_maze.set_ylim(GRID - 0.5, -0.5)
    ax_maze.set_xticks([])
    ax_maze.set_yticks([])
    ax_maze.set_title("Maze Pathfinder — 30×30", color='white', fontsize=11, pad=6, fontweight='500')
    
    # ── Info Panel ──
    ax_info.clear()
    ax_info.set_facecolor(UI_COLORS["info_bg"])
    ax_info.set_xticks([])
    ax_info.set_yticks([])
    for spine in ax_info.spines.values():
        spine.set_edgecolor("#30363d")
    
    y = 0.97
    def txt(text, x=0.04, dy=0.055, color="white", size=8.5, weight='normal'):
        nonlocal y
        ax_info.text(x, y, text, transform=ax_info.transAxes,
                     color=color, fontsize=size, va='top', fontfamily='monospace',
                     fontweight=weight)
        y -= dy
    
    # Algorithms section
    txt("ALGORITHMS", size=9, color="#8b949e", weight='bold', dy=0.04)
    active = state["algo"]
    for k, label in [("astar","A*"), ("bfs","BFS"), ("dfs","DFS")]:
        col = "#60a5fa" if k=="astar" else "#fb923c" if k=="bfs" else "#c084fc"
        marker = "▶ " if (k == active or active == "all") else "  "
        txt(f"{marker}{label}", color=col if (k==active or active=='all') else "#8b949e", dy=0.045)
    
    # Results section
    y -= 0.02
    txt("RESULTS", size=9, color="#8b949e", weight='bold', dy=0.04)
    path_cols = {"astar": "#60a5fa", "bfs": "#fb923c", "dfs": "#c084fc"}
    if state["paths"]:
        for k, (path, cost) in state["paths"].items():
            lbl = {"astar":"A*","bfs":"BFS","dfs":"DFS"}[k]
            txt(f"{lbl}: {len(path)}steps cost={cost:.1f}", color=path_cols[k], dy=0.045)
        best = min(state["paths"].items(), key=lambda x: x[1][1])
        lbl = {"astar":"A*","bfs":"BFS","dfs":"DFS"}[best[0]]
        txt(f"★ Best: {lbl} cost={best[1][1]:.1f}", color="#fbbf24", dy=0.045)
    else:
        txt("No paths yet", color="#8b949e", dy=0.045)
    
    # Terrain costs
    y -= 0.02
    txt("TERRAIN COSTS", size=9, color="#8b949e", weight='bold', dy=0.04)
    for label, cost_val, col in [
        ("Empty  ×1", 1, "#e5e7eb"),
        ("Mud    ×3", 3, "#d97706"),
        ("Water  ×5", 5, "#3b82f6"),
        ("Ice    ×2", 2, "#8b5cf6"),
        ("Wall   ✗",  0, "#4b5563"),
    ]:
        txt(f"  {label}", color=col, dy=0.043)
    
    # Edit mode
    y -= 0.02
    txt("EDIT MODE", size=9, color="#8b949e", weight='bold', dy=0.04)
    em = state["edit_mode"]
    em_txt = f"  {em.upper()} — click maze" if em else "  None (use buttons)"
    txt(em_txt, color="#fbbf24" if em else "#8b949e", dy=0.045)
    
    # Log
    y -= 0.02
    txt("LOG", size=9, color="#8b949e", weight='bold', dy=0.04)
    for msg in state["log"][-6:]:
        col = "#4ade80" if msg.startswith("✓") or msg.startswith("★") else \
              "#f87171" if msg.startswith("✗") else "#8b949e"
        txt(msg[:32], color=col, dy=0.043, size=7.5)
    
    # Legend swatches
    y -= 0.01
    for col, label in [("#60a5fa","A*"), ("#fb923c","BFS"), ("#c084fc","DFS")]:
        ax_info.add_patch(mpatches.Rectangle((0.04, y - 0.018), 0.06, 0.018,
            transform=ax_info.transAxes, facecolor=col, edgecolor='none'))
        ax_info.text(0.12, y - 0.008, label, transform=ax_info.transAxes,
                     color='white', fontsize=7, va='center', fontfamily='monospace')
        y -= 0.035
    
    fig.canvas.draw_idle()

def create_ui(state):
    """
    Create matplotlib figure and UI components (buttons, event handlers).
    
    Sets up:
    1. Figure and axes layout
    2. Button widgets (9 buttons across bottom)
    3. Button callbacks and event handlers
    4. Mouse click handler for edit mode
    
    Returns: (fig, ax_maze, ax_info, btns)
    """
    # ── Figure Setup ───
    fig = plt.figure(figsize=(13, 8), facecolor=UI_COLORS["figure_bg"])
    fig.canvas.manager.set_window_title("Maze Pathfinder")
    
    # Layout
    ax_maze = fig.add_axes([0.01, 0.12, 0.58, 0.84])
    ax_maze.set_facecolor(UI_COLORS["maze_bg"])
    ax_info = fig.add_axes([0.61, 0.12, 0.20, 0.84])
    ax_info.set_facecolor(UI_COLORS["info_bg"])
    
    # ── Buttons Setup ───
    btn_style = dict(color="#161b22", hovercolor="#21262d")
    W, GAP = 0.098, 0.004
    positions = [0.01 + i * (W + GAP) for i in range(9)]
    
    axes_btns = {
        "new_map":   fig.add_axes([positions[0], 0.03, W, 0.06]),
        "find":      fig.add_axes([positions[1], 0.03, W, 0.06]),
        "switch_algo": fig.add_axes([positions[2], 0.03, W, 0.06]),
        "all":       fig.add_axes([positions[3], 0.03, W, 0.06]),
        "set_start": fig.add_axes([positions[4], 0.03, W, 0.06]),
        "set_end":   fig.add_axes([positions[5], 0.03, W, 0.06]),
        "draw_wall": fig.add_axes([positions[6], 0.03, W, 0.06]),
        "clear":     fig.add_axes([positions[7], 0.03, W, 0.06]),
        "save":      fig.add_axes([positions[8], 0.03, W, 0.06]),
    }
    
    btns = {k: Button(axes_btns[k], BUTTON_LABELS[k], **btn_style) for k in axes_btns}
    
    # Style all buttons
    for k, btn in btns.items():
        btn.label.set_color("white")
        btn.label.set_fontsize(7.5)
    
    # ── Special styling for Switch Algorithm button ──
    def refresh_switch_btn():
        algo = state["algo"]
        btns["switch_algo"].label.set_text(ALGO_LABELS[algo])
        btns["switch_algo"].label.set_color(ALGO_TEXT[algo])
        btns["switch_algo"].label.set_fontweight("bold")
        axes_btns["switch_algo"].set_facecolor(ALGO_COLORS[algo])
        btns["switch_algo"].color = ALGO_COLORS[algo]
        btns["switch_algo"].hovercolor = ALGO_HOVER[algo]
    
    refresh_switch_btn()
    
    # ── Button Callbacks ───
    def cb_new_map(event):
        from maze import generate_map
        generate_map(state)
        draw(fig, ax_maze, ax_info, state)
    
    def cb_find(event):
        algo = state["algo"]
        if algo == "all":
            run_all(state)
        else:
            if not run_algo(state, algo):
                state["log"].append("→ Trying alternate routes...")
                found = False
                for fallback in ["astar", "bfs", "dfs"]:
                    if fallback != algo and run_algo(state, fallback):
                        state["log"].append(f"→ Rerouted via {fallback.upper()}!")
                        found = True
                        break
                if not found:
                    state["log"].append("→ All routes blocked! Regenerate map.")
        draw(fig, ax_maze, ax_info, state)
    
    def cb_all(event):
        run_all(state)
        draw(fig, ax_maze, ax_info, state)
    
    def cb_set_start(event):
        state["edit_mode"] = "start" if state["edit_mode"] != "start" else None
        msg = "Click maze to place START" if state["edit_mode"] else "Edit mode off"
        state["log"].append(msg)
        if len(state["log"]) > 8:
            state["log"] = state["log"][-8:]
        draw(fig, ax_maze, ax_info, state)
    
    def cb_set_end(event):
        state["edit_mode"] = "end" if state["edit_mode"] != "end" else None
        msg = "Click maze to place END" if state["edit_mode"] else "Edit mode off"
        state["log"].append(msg)
        if len(state["log"]) > 8:
            state["log"] = state["log"][-8:]
        draw(fig, ax_maze, ax_info, state)
    
    def cb_draw_wall(event):
        state["edit_mode"] = "wall" if state["edit_mode"] != "wall" else None
        msg = "Click maze to toggle walls" if state["edit_mode"] else "Edit mode off"
        state["log"].append(msg)
        if len(state["log"]) > 8:
            state["log"] = state["log"][-8:]
        draw(fig, ax_maze, ax_info, state)
    
    def cb_clear(event):
        state["paths"] = {}
        state["explored"] = {}
        state["traffic"] = np.zeros((GRID, GRID), dtype=float)
        state["log"].append("Paths cleared.")
        if len(state["log"]) > 8:
            state["log"] = state["log"][-8:]
        draw(fig, ax_maze, ax_info, state)
    
    def cb_save(event):
        fname = f"maze_solution_{int(time.time())}.png"
        fig.savefig(f"/mnt/user-data/outputs/{fname}", dpi=150, bbox_inches='tight',
                    facecolor=fig.get_facecolor())
        state["log"].append(f"Saved: {fname}")
        if len(state["log"]) > 8:
            state["log"] = state["log"][-8:]
        draw(fig, ax_maze, ax_info, state)
    
    def cb_switch_algo(event):
        cur = state["algo"]
        nxt = ALGO_CYCLE[(ALGO_CYCLE.index(cur) + 1) % len(ALGO_CYCLE)]
        state["algo"] = nxt
        refresh_switch_btn()
        lbl = {"astar": "A*", "bfs": "BFS", "dfs": "DFS", "all": "ALL"}[nxt]
        state["log"].append(f"Algorithm → {lbl}")
        if len(state["log"]) > 8:
            state["log"] = state["log"][-8:]
        fig.canvas.draw_idle()
        draw(fig, ax_maze, ax_info, state)
    
    def cb_click(event):
        if event.inaxes != ax_maze or state["edit_mode"] is None:
            return
        x, y = int(round(event.xdata)), int(round(event.ydata))
        if not inbounds(x, y):
            return
        mode = state["edit_mode"]
        if mode == "start":
            state["start"] = (x, y)
            state["grid"][y][x] = EMPTY
            state["edit_mode"] = None
            state["log"].append(f"Start set → ({x},{y})")
            if len(state["log"]) > 8:
                state["log"] = state["log"][-8:]
        elif mode == "end":
            state["end"] = (x, y)
            state["grid"][y][x] = EMPTY
            state["edit_mode"] = None
            state["log"].append(f"End set → ({x},{y})")
            if len(state["log"]) > 8:
                state["log"] = state["log"][-8:]
        elif mode == "wall":
            if (x, y) != state["start"] and (x, y) != state["end"]:
                cur = state["grid"][y][x]
                state["grid"][y][x] = EMPTY if cur == WALL else WALL
        draw(fig, ax_maze, ax_info, state)
    
    # Connect callbacks
    btns["new_map"].on_clicked(cb_new_map)
    btns["find"].on_clicked(cb_find)
    btns["switch_algo"].on_clicked(cb_switch_algo)
    btns["all"].on_clicked(cb_all)
    btns["set_start"].on_clicked(cb_set_start)
    btns["set_end"].on_clicked(cb_set_end)
    btns["draw_wall"].on_clicked(cb_draw_wall)
    btns["clear"].on_clicked(cb_clear)
    btns["save"].on_clicked(cb_save)
    fig.canvas.mpl_connect("button_press_event", cb_click)
    
    return fig, ax_maze, ax_info, btns
