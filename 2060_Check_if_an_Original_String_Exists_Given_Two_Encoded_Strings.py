class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        m, n = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            state = (i, j, diff)

            if state in memo:
                return memo[state]

            if i == m and j == n:
                return diff == 0

            result = False

            # Decode numbers from s1
            if i < m and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, m)):
                    if not s1[k].isdigit():
                        break

                    num = num * 10 + int(s1[k])

                    if dfs(k + 1, j, diff + num):
                        result = True
                        break

            # Decode numbers from s2
            elif j < n and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, n)):
                    if not s2[k].isdigit():
                        break

                    num = num * 10 + int(s2[k])

                    if dfs(i, k + 1, diff - num):
                        result = True
                        break

            # Extra wildcard characters from s1
            elif diff > 0:
                if j < n:
                    result = dfs(i, j + 1, diff - 1)

            # Extra wildcard characters from s2
            elif diff < 0:
                if i < m:
                    result = dfs(i + 1, j, diff + 1)

            # Match literal characters
            elif i < m and j < n and s1[i] == s2[j]:
                result = dfs(i + 1, j + 1, 0)

            memo[state] = result
            return result

        return dfs(0, 0, 0)
