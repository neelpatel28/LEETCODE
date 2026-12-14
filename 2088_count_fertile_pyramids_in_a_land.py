class Solution(object):
    def countPyramids(self, grid):
        m, n = len(grid), len(grid[0])
        ans = 0

        dp = [[0] * n for _ in range(m)]

        # Count downward-pointing pyramids
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i][j] = 1

                    if i > 0 and 0 < j < n - 1:
                        dp[i][j] += min(
                            dp[i - 1][j - 1],
                            dp[i - 1][j],
                            dp[i - 1][j + 1]
                        )

                    ans += dp[i][j] - 1

        # Count upward-pointing pyramids
        dp = [[0] * n for _ in range(m)]

        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i][j] = 1

                    if i < m - 1 and 0 < j < n - 1:
                        dp[i][j] += min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        )

                    ans += dp[i][j] - 1

        return ans
