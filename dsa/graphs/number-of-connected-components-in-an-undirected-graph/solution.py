# Pattern: Depth-first search
# Time: O(E + V) | Space: O(E + V) where E=edges and V=vertices
# Tripped up on: count should be in main loop.

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visit = set()
        count = 0

        def dfs(node, prev):
            if node in visit:
                return
            
            visit.add(node)
            for nei in adj[node]:
                if nei == prev:
                    continue
                else:
                    dfs(nei, node)

        i = 0
        while len(visit) < n:
            count += 1
            while i in visit:
                i+= 1
            dfs(i, -1)
        return count

