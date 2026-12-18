from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        total_cost = pref_cost[n]
        INF = 10**30

        # dp[i] = minimum cost to partition nums[i..n-1]
        dp = [0] * (n + 1)
        dp[n] = 0

        for i in range(n - 1, -1, -1):
            best = INF
            base_k = k * (total_cost - pref_cost[i])
            for j in range(i, n):
                seg_cost = pref_cost[j + 1] - pref_cost[i]
                cur = (pref_nums[j + 1] + k) * seg_cost + k * (total_cost - pref_cost[j + 1]) + dp[j + 1]
                # Equivalent to:
                # pref_nums[j + 1] * seg_cost + base_k + dp[j + 1]
                if cur < best:
                    best = cur
            dp[i] = best

        return dp[0]