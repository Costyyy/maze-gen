import json
import random

def generate_maze(cols, rows):
    # each cell tracks which walls are still standing: N, S, E, W
    visited = [[False] * cols for _ in range(rows)]
    walls = [[(True, True, True, True)] * cols for _ in range(rows)]  # N S E W

    def carve(x, y):
        visited[y][x] = True
        directions = [(0,-1,0,1),(0,1,1,0),(1,0,2,3),(-1,0,3,2)]  # dx,dy,remove,opposite
        random.shuffle(directions)
        for dx, dy, wall, opp in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < cols and 0 <= ny < rows and not visited[ny][nx]:
                w = list(walls[y][x]); w[wall] = False; walls[y][x] = tuple(w)
                w = list(walls[ny][nx]); w[opp] = False; walls[ny][nx] = tuple(w)
                carve(nx, ny)

    carve(0, 0)
    return walls
