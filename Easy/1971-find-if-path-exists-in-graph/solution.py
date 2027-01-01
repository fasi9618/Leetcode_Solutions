from collections import deque

class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int):

        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def BFS(start, desti):
            q = deque([start])
            visited = set([start])

            while q:
                a = q.popleft()

                if a == desti:
                    return True

                for i in adj[a]:
                    if i not in visited:
                        visited.add(i)
                        q.append(i)

            return False

        return BFS(source, destination)
