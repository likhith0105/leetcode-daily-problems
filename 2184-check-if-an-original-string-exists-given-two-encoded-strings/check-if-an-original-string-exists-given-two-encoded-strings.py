from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def expand_lengths(s: str, idx: int) -> list[tuple[int, int]]:
            res = []
            val = 0
            k = idx
            while k < len(s) and s[k].isdigit() and k - idx < 3:
                val = val * 10 + int(s[k])
                k += 1
                res.append((k, val))
            return res

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if i < n1 and s1[i].isdigit():
                for k, val in expand_lengths(s1, i):
                    if dp(k, j, diff + val):
                        return True
                return False

            if j < n2 and s2[j].isdigit():
                for k, val in expand_lengths(s2, j):
                    if dp(i, k, diff - val):
                        return True
                return False

            if diff > 0:
                return j < n2 and dp(i, j + 1, diff - 1)

            if diff < 0:
                return i < n1 and dp(i + 1, j, diff + 1)

            if i == n1 or j == n2 or s1[i] != s2[j]:
                return False

            return dp(i + 1, j + 1, 0)

        return dp(0, 0, 0)
        