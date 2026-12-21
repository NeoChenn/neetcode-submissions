class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}
        def recursion(r, c):
            if (r, c) in memo:
                return memo[(r, c)]
            if r < 0 or c < 0 or r >= m or c >= n:
                return 0
            if r == m - 1 and c == n - 1:
                    return 1
            memo[(r, c)] = recursion(r + 1, c) + recursion(r, c + 1)
            return memo[(r, c)]
        return recursion(0, 0)