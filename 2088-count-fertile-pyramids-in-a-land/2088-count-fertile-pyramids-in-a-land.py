class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0

        up = [row[:] for row in grid]
        for r in range(m - 2, -1, -1):
            for c in range(1, n - 1):
                if up[r][c]:
                    up[r][c] = 1 + min(up[r + 1][c - 1], up[r + 1][c], up[r + 1][c + 1])
                    ans += up[r][c] - 1

        down = [row[:] for row in grid]
        for r in range(1, m):
            for c in range(1, n - 1):
                if down[r][c]:
                    down[r][c] = 1 + min(down[r - 1][c - 1], down[r - 1][c], down[r - 1][c + 1])
                    ans += down[r][c] - 1

        return ans