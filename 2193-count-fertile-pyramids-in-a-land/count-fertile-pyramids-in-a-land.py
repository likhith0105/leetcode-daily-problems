class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count_directed(rows: list[list[int]]) -> int:
            # dp[r][c] = max height of a pyramid with apex at (r, c)
            dp = [[0] * n for _ in range(len(rows))]
            total = 0

            for r in range(len(rows) - 1, -1, -1):
                for c in range(n):
                    if rows[r][c] == 0:
                        continue
                    if r + 1 < len(rows) and 0 < c and c + 1 < n:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1],
                        )
                    else:
                        dp[r][c] = 1

                    # Exclude single-cell plots (height 1)
                    if dp[r][c] > 1:
                        total += dp[r][c] - 1

            return total

        pyramids = count_directed(grid)
        inverse_pyramids = count_directed(grid[::-1])
        return pyramids + inverse_pyramids