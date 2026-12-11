class Solution(object):
    def canMakeSubsequence(self, s, t):
        n, m = len(s), len(t)

        if n > m:
            return False

        prefix = [m + 1] * (n + 1)
        prefix[0] = -1

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                break

            prefix[i + 1] = j
            j += 1

        if prefix[n] != m + 1:
            return True

        suffix = [-1] * (n + 1)
        suffix[n] = m

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                break

            suffix[i] = j
            j -= 1

        for i in range(n):
            if prefix[i] != m + 1 and suffix[i + 1] != -1:
                if prefix[i] + 1 < suffix[i + 1]:
                    return True

        return False
