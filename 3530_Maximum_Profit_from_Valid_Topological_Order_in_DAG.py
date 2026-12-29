class Solution(object):
    def maxProfit(self, n, edges, score):
        size = 1 << n
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            if dp[mask] == -1:
                continue

            pos = bin(mask).count('1') + 1

            for i in range(n):
                bit = 1 << i

                if (mask & bit) == 0 and (mask & pre[i]) == pre[i]:
                    new_mask = mask | bit
                    profit = dp[mask] + score[i] * pos

                    if profit > dp[new_mask]:
                        dp[new_mask] = profit

        return dp[size - 1]
