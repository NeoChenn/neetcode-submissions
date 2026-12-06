class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        """
        dfs method:
        create adjList from edges
        Starting from node 0, run dfs and keep track of visited nodes until all reachable nodes have been visited and increment count by 1.
        repeat this from node 1 until n, skipping visited nodes
        """

        adjList = {}
        for i in range(n):
            adjList[i] = []
        for a, b in edges:
            adjList[a].append(b)
            adjList[b].append(a)

        visited = set()
        count = 0
        
        def dfs(n):
            if n in visited:
                return
            
            visited.add(n)
            for nei in adjList[n]:
                dfs(nei)
        
        for i in range(n):
            if i not in visited:
                dfs(i)
                count += 1
        
        return count