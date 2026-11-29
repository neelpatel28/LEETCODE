class Solution(object):
    def friendRequests(self, n, restrictions, requests):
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

        ans = []

        for u, v in requests:
            ru = find(u)
            rv = find(v)

            if ru == rv:
                ans.append(True)
                continue

            valid = True

            for x, y in restrictions:
                rx = find(x)
                ry = find(y)

                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    valid = False
                    break

            if valid:
                union(ru, rv)

            ans.append(valid)

        return ans
