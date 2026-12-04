import random

# Create a 5x5 grid
grid = [[0, 0, 0, 0, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0]]

# 0 = Empty land, 1 = Urban land

print("Initial Grid:")
for row in grid:
    print(row)

# Simulate urban growth
for t in range(5):
    new_grid = [row[:] for row in grid]

    for i in range(5):
        for j in range(5):

            if grid[i][j] == 0:
                count = 0

                for x in range(max(0, i-1), min(5, i+2)):
                    for y in range(max(0, j-1), min(5, j+2)):
                        if grid[x][y] == 1:
                            count += 1

                if count >= 2 and random.random() < 0.5:
                    new_grid[i][j] = 1

    grid = new_grid

print("\nFinal Urban Growth:")
for row in grid:
    print(row)

print("\nTotal Urban Cells:", sum(row.count(1) for row in grid))
