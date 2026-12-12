class Solution(object):
    def maxProduct(self, nums):
        max1 = 0
        max2 = 0

        for num in nums:
            x = abs(num)

            if x >= max1:
                max2 = max1
                max1 = x
            elif x > max2:
                max2 = x

        return max1 * max2 * 100000
