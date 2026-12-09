class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        allowed = {}

        for x, y in mappings:
            if x not in allowed:
                allowed[x] = set()
            allowed[x].add(y)

        m = len(s)
        n = len(sub)

        for i in range(m - n + 1):
            for j in range(n):
                if s[i + j] != sub[j]:
                    if sub[j] not in allowed or s[i + j] not in allowed[sub[j]]:
                        break
            else:
                return True

        return False
