class Solution:
    def numIslands(self, grid):
        n, m = len(grid), len(grid[0])
        islands = 0

        for i in range(n):
            for j in range(m):
                if grid[i][j] == "0":
                    continue

                islands += 1
                grid[i][j] = "0"
                stack = [(i, j)]
                while stack:
                    x, y = stack.pop()
                    for a, b in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                        if 0 <= a < n and 0 <= b < m and grid[a][b] == "1":
                            grid[a][b] = "0"
                            stack.append((a, b))

        return islands
