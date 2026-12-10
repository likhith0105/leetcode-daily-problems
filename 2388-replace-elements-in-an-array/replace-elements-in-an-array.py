class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        val_to_idx = {val: i for i, val in enumerate(nums)}

        for old_val, new_val in operations:
            idx = val_to_idx.pop(old_val)
            nums[idx] = new_val
            val_to_idx[new_val] = idx

        return nums