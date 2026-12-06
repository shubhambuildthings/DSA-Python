from collections import defaultdict, Counter


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        out_deg = Counter()
        in_deg = Counter()

        for u, v in pairs:
            graph[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        start = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start = node
                break

        result = []

        def dfs(u: int) -> None:
            while graph[u]:
                v = graph[u].pop()
                dfs(v)
                result.append([u, v])

        dfs(start)
        return result[::-1]
