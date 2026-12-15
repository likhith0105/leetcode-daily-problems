class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        ans = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 0:
                    continue
                if r > 0 and land[r - 1][c] == 1:
                    continue
                if c > 0 and land[r][c - 1] == 1:
                    continue

                col = c
                while col + 1 < n and land[r][col + 1] == 1:
                    col += 1

                row = r
                while row + 1 < m and land[row + 1][col] == 1:
                    row += 1

                ans.append([r, c, row, col])

        return ans