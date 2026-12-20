class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        result = 0

        for sign in (1, -1):
            stack = []

            for right in range(n + 1):
                while stack and (
                    right == n or
                    sign * nums[stack[-1]] < sign * nums[right]
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1

                    result += sign * nums[mid] * (mid - left) * (right - mid)

                stack.append(right)

        return result
