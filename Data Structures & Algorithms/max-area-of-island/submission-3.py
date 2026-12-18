class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        visited = set()

        def dfs(r, c):
            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]) or grid[r][c] == 0 or (r, c) in visited:
                return 0

            visited.add((r, c))
            area = 1
            for rNei, cNei in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                area += dfs(rNei, cNei)
            return area

        res = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                res = max(res, dfs(r, c))
        return res
