class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        from collections import defaultdict

        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x, y):
            rx = find(x)
            ry = find(y)

            if rx == ry:
                return

            if rank[rx] < rank[ry]:
                rx, ry = ry, rx

            parent[ry] = rx

            if rank[rx] == rank[ry]:
                rank[rx] += 1

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(s[i])

        for chars in groups.values():
            chars.sort(reverse=True)

        result = []

        for i in range(n):
            result.append(groups[find(i)].pop())

        return ''.join(result)
