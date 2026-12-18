from collections import deque

grid = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 0, 0, 0]
]


def bfs_grid(grid, start, finish):
    row, column = start
    if grid[row][column] == 1:
        return -1

    queue = deque([(row, column, 0)])
    visited = {start}
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    while queue:
        row, column, steps = queue.popleft()
        if (row, column) == finish:
            return steps

        for down, right in directions:
            next_row = row + down
            next_column = column + right
            if 0 <= next_row < len(grid) and 0 <= next_column < len(grid[0]):
                cell = (next_row, next_column)
                if grid[next_row][next_column] == 0 and cell not in visited:
                    visited.add(cell)
                    queue.append((next_row, next_column, steps + 1))

    return -1


print("Steps from (0, 0) to (0, 4):", bfs_grid(grid, (0, 0), (0, 4)))
