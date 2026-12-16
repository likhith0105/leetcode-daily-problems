from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Base answer without replacing any element (or extending a run by 1)
        ans = max(max(left), max(right))

        for i in range(n):
            l_len = left[i - 1] if i > 0 else 0
            r_len = right[i + 1] if i + 1 < n else 0

            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, l_len + r_len + 1)
            else:
                ans = max(ans, max(l_len, r_len) + 1)

        return ans