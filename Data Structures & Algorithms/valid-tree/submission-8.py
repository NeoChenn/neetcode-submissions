class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """
        for a tree to be valid, there cannot be any cycles and is fully connected
        create an adjList
        use dfs to traverse graph.
        to check for cycles, keep a visited set and do not visit parent
        after dfs, check that every node is in the set for connectedness.
        """
        adjList = {i : [] for i in range(n)}
        for u, v in edges:
            adjList[u].append(v)
            adjList[v].append(u)

        visited = set()
        def dfs(node, par):
            if node in visited:
                return False

            visited.add(node)
            for nei in adjList[node]:
                if nei != par:
                    if not dfs(nei, node):
                        return False
            return True
        if dfs(0, -1) and len(visited) == n:
            return True
        return False
        
