#Done by with the help of ChatGPT, Just Making sure to give credit where it's due.
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x: int, y: int) -> None:
            rootX, rootY = find(x), find(y)
            if rootX != rootY:
                if size[rootX] < size[rootY]:
                    rootX, rootY = rootY, rootX
                parent[rootY] = rootX
                size[rootX] += size[rootY]

        result = []

        for u, v in requests:
            rootU, rootV = find(u), find(v)
            can_friend = True

            for x, y in restrictions:
                rootX, rootY = find(x), find(y)
                if (rootU == rootX and rootV == rootY) or (rootU == rootY and rootV == rootX):
                    can_friend = False
                    break

            result.append(can_friend)

            if can_friend:
                union(u, v)

        return result