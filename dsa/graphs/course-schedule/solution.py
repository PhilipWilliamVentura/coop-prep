# Pattern: Depth-first search
# Time: O(n + p) | Space: O(n + p)
# Tripped up on: Use adjacency list and dfs on each courses.

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = { i:[] for i in range(numCourses) }
        for req in prerequisites:
                preMap[req[0]].append(req[1])

        visit = set()
        def dfs(course):
            if course in visit:
                return False
            if preMap[course] == []:
                return True
            visit.add(course)
            for pre in preMap[course]:
                if not dfs(pre):
                    return False
            visit.remove(course)
            preMap[course] = []
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True
