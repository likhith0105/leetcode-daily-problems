class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left = [1] * n
        left[1] = 2
        ans = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
            if left[i] > ans:
                ans = left[i]

        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
            if right[i] > ans:
                ans = right[i]

        ans = min(n, ans + 1)

        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)

            if 0 < i < n - 1:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    diff = span // 2

                    l_len = 1
                    if i >= 2 and nums[i - 1] - nums[i - 2] == diff:
                        l_len = left[i - 1]

                    r_len = 1
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == diff:
                        r_len = right[i + 1]

                    ans = max(ans, l_len + 1 + r_len)

        return ans