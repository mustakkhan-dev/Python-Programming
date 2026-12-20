def cherryPickup(grid):
    n = len(grid)

    dp = [[-1] * n for _ in range(n)]
    dp[0][0] = grid[0][0]

    for k in range(1, 2 * n - 1):
        curr = [[-1] * n for _ in range(n)]

        for i in range(n):
            j = k - i

            if j < 0 or j >= n or grid[i][j] == -1:
                continue

            for x in range(n):
                y = k - x

                if y < 0 or y >= n or grid[x][y] == -1:
                    continue

                best = -1

                for a in range(2):
                    for b in range(2):
                        pi = i - a
                        px = x - b

                        if pi >= 0 and px >= 0:
                            best = max(best, dp[pi][px])

                if best >= 0:
                    curr[i][x] = best + grid[i][j]

                    if i != x:
                        curr[i][x] += grid[x][y]

        dp = curr

    return max(0, dp[n - 1][n - 1])

# Test the program
grid = [
    [0, 1, 1],
    [1, 1, -1],
    [1, 1, 0]
]

result = cherryPickup(grid)
print("Maximum cherries collected:", result)