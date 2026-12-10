class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        pos = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            idx = pos.pop(old)
            nums[idx] = new
            pos[new] = idx

        return nums
