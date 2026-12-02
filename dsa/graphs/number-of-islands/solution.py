# Pattern: Depth-first search
# Time: O(m * n) | Space: O(m * n)
# Tripped up on: recursively call dfs but dont return until after all if statements
# and use a set to keep all visited positions (tuples)
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visit = set()
        count = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] != "1":
                    continue
                if (r, c) not in visit:
                    def dfs(r, c):
                        visit.add((r, c))
                        if r > 0 and grid[r - 1][c] == "1" and (r-1, c) not in visit:
                            dfs(r-1, c)
                        if c > 0 and grid[r][c - 1] == "1" and (r, c-1) not in visit:
                            dfs(r, c-1)
                        if r < len(grid)-1 and grid[r + 1][c] == "1" and (r+1, c) not in visit:
                            dfs(r+1, c)
                        if c < len(grid[0])-1 and grid[r][c + 1] == "1" and (r, c+1) not in visit:
                            dfs(r, c+1)
                        return
                    dfs(r, c)
                    count += 1
        return count