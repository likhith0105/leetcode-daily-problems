class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max1 = max2 = 0
        for x in nums:
            val = abs(x)
            if val >= max1:
                max2 = max1
                max1 = val
            elif val > max2:
                max2 = val
        return 100_000 * max1 * max2