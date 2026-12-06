class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        """
        Run DFS on each square. O(n^2) time complexity where n is the number of squares
        """
        path = set()
        def dfs(row, col, i):
            if row < 0 or col < 0 or row >= len(board) or col >= len(board[0]) or (row, col) in path or board[row][col] != word[i]:
                return False
            if board[row][col] == word[i] and i == len(word) - 1:
                return True

            path.add((row, col))
            for h, v in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
                if dfs(row + h, col + v, i + 1):
                    return True
            path.remove((row, col))
            return False

        for row in range(len(board)):
            for col in range(len(board[0])):
                if dfs(row, col, 0):
                    return True
                path.clear()
        return False