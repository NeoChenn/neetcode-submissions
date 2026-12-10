# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node, lo, hi):
            if not node:
                return True
            left = dfs(node.left, lo, node.val)
            right = dfs(node.right, node.val, hi)
            if left and right and node.val < hi and node.val > lo:
                return True
            return False

            
            
        return dfs(root, float('-inf'), float('inf'))
            