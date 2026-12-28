class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n, i + v + 1)

                diff[left] += 1
                diff[right] -= 1

        diff[n] += 1

        coverage = 0
        length = 0
        ans = 0

        for i in range(n + 1):
            coverage += diff[i]

            if coverage > 0:
                ans += (length + 2) // 3
                length = 0
            else:
                length += 1

        return ans
