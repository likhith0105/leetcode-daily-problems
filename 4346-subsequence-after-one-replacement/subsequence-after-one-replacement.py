class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        INF = m + 1
        # earliest[i] = earliest index in t where s[:i] finishes matching
        earliest = [INF] * n
        t_idx = 0
        for i in range(n):
            if i == 0:
                earliest[i] = -1
            else:
                while t_idx < m and t[t_idx] != s[i - 1]:
                    t_idx += 1
                if t_idx == m:
                    break
                earliest[i] = t_idx
                t_idx += 1

        # latest[i] = latest index in t where s[i+1:] starts matching
        latest = [-INF] * n
        t_idx = m - 1
        for i in range(n - 1, -1, -1):
            if i == n - 1:
                latest[i] = m
            else:
                while t_idx >= 0 and t[t_idx] != s[i + 1]:
                    t_idx -= 1
                if t_idx < 0:
                    break
                latest[i] = t_idx
                t_idx -= 1

        # Check if s is already a subsequence (0 replacements)
        if earliest[n - 1] != INF:
            for k in range(earliest[n - 1] + 1, m):
                if t[k] == s[n - 1]:
                    return True

        # At least one index k exists strictly between earliest[i] and latest[i]
        # iff earliest[i] + 1 < latest[i]
        for i in range(n):
            if earliest[i] != INF and latest[i] != -INF:
                if earliest[i] + 1 < latest[i]:
                    return True

        return False