class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = [0] * 26

        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        distinct = [f for f in freq if f > 0]

        if len(distinct) <= k:
            return 0

        distinct.sort()

        deletions = 0
        remove = len(distinct) - k

        for i in range(remove):
            deletions += distinct[i]

        return deletions
