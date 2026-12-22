from collections import deque

def shortest_path(grid: list[str]) -> list[tuple[int, int]]:
    rows, cols = len(grid), len(grid[0])
    start = end = None
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)
            elif grid[r][c] == "E":
                end = (r, c)

    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        (r, c), path = queue.popleft()
        if (r, c) == end:
            return path
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            nxt = (nr, nc)
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))

    return []

if __name__ == "__main__":
    maze = [
        "S.#######",
        ".#......#",
        ".#.###.#.",
        ".#...#..E",
        "#########",
    ]
    path = shortest_path(maze)
    print(f"Steps: {len(path) - 1}", path)