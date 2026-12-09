class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        For each square, run DFS. If 1, turn it to 0 and increment count by one
        """
        def dfs(r, c):
            if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]) or grid[r][c] == "0":
                return

            grid[r][c] = "0"
            for rNei, cNei in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                dfs(rNei, cNei)

        count = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    count += 1
                    dfs(r, c)

        return count