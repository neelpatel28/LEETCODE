class Solution(object):
    def validArrangement(self, pairs):
        from collections import defaultdict

        graph = defaultdict(list)
        degree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
