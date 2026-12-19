# Pattern: Depth-first search
# Time: O(E + V) | Space: O(E + V) where E=edges and V=vertices
# Tripped up on: use adjacency list where index represents nodes and elements represents nei

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > (n-1):
            return False
        
        adj = [[] for i in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visit = set()
        def dfs(node, prev):
            if node in visit:
                return False
            
            visit.add(node)
            for n in adj[node]:
                    if n == prev:
                        continue
                    if not dfs(n, node):
                        return False
            return True
        
        return dfs(0, -1) and len(visit) == n