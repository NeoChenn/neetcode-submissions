class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        need to detect cycles in directed graphs
        False if cycles are detected. True otherwise
        """
        adjList = {i : [] for i in range(numCourses)}
        for u, v in prerequisites:
            adjList[v].append(u)

        visited = set() #nodes where all nei's have been visited without cycles
        path = set() #nodes in the current path

        def dfs(i):
            if i in visited:
                return True
            if i in path:
                return False

            path.add(i)
            for nei in adjList[i]:
                if not dfs(nei):
                    return False
            path.remove(i)
            visited.add(i)
            return True

        for i in range(numCourses):
            if i not in visited:
                if not dfs(i):
                    return False
        return True
