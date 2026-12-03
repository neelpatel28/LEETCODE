class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        from collections import defaultdict, deque

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = defaultdict(list)
        item_graph = defaultdict(list)

        group_indegree = [0] * m
        item_indegree = [0] * n

        group_items = [[] for _ in range(m)]

        for i in range(n):
            group_items[group[i]].append(i)

        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree, nodes):
            queue = deque(x for x in nodes if indegree[x] == 0)
            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for nxt in graph[node]:
                    indegree[nxt] -= 1

                    if indegree[nxt] == 0:
                        queue.append(nxt)

            return result if len(result) == len(nodes) else []

        sorted_groups = topo_sort(group_graph, group_indegree, range(m))

        if not sorted_groups:
            return []

        result = []

        for g in sorted_groups:
            items = group_items[g]

            if not items:
                continue

            sorted_items = topo_sort(item_graph, item_indegree, items)

            if not sorted_items:
                return []

            result.extend(sorted_items)

        return result
