rows, cols = map(int, input("Enter rows and columns : ").split())
grid = []

print("Enter the grid using 0 for water and 1 for land :")
for _ in range(rows):
    grid.append(list(map(int, input().split())))

def dfs(r, c):
    if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
        return

    grid[r][c] = 0
    dfs(r + 1, c)
    dfs(r - 1, c)
    dfs(r, c + 1)
    dfs(r, c - 1)

islands = 0
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 1:
            islands += 1
            dfs(r, c)

print(islands)
