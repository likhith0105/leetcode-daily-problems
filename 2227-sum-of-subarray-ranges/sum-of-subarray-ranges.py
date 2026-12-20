class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_subarray_mins(is_max: bool) -> int:
            stack: list[int] = []
            total = 0

            def dominates(a: int, b: int) -> bool:
                return a >= b if is_max else a <= b

            for i in range(n + 1):
                cur = float("inf") if (i == n and is_max) else (float("-inf") if i == n else nums[i])
                while stack and (i == n or dominates(cur, nums[stack[-1]])):
                    mid = stack.pop()
                    left = mid - stack[-1] if stack else mid + 1
                    right = i - mid
                    total += nums[mid] * left * right
                stack.append(i)
            return total

        return sum_subarray_mins(True) - sum_subarray_mins(False)