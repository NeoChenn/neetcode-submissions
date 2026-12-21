class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        """
        recursive function returns the length of the longest subsequence between the two strings at    index i and index j
        """
        memo = {}
        def recursion(i, j):
            if i >= len(text1) or j >= len(text2):
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            
            if text1[i] == text2[j]:
                memo[(i, j)] = 1 + recursion(i + 1, j + 1)
                return memo[(i, j)]
            memo[(i, j)] = max(recursion(i + 1, j), recursion(i, j + 1))
            return memo[(i, j)]
        return recursion(0, 0)