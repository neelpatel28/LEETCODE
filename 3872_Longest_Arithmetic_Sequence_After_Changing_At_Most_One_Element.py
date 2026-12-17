class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)

        left = [1] + [2] * (n - 1)
        right = left[::-1]

        # Longest arithmetic subarray ending at each index
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        # Longest arithmetic subarray starting at each index
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Change the first or last element
        ans = max(left[n - 2], right[1]) + 1

        # Try changing every middle element
        for i in range(1, n - 1):
            diff, rem = divmod(nums[i + 1] - nums[i - 1], 2)

            curr = max(left[i - 1], right[i + 1]) + 1

            if rem == 0:
                l = 1
                r = 1

                if i > 1 and nums[i - 1] - nums[i - 2] == diff:
                    l = left[i - 1]

                if i + 2 < n and nums[i + 2] - nums[i + 1] == diff:
                    r = right[i + 1]

                curr = max(curr, l + r + 1)

            ans = max(ans, curr)

        return ans
