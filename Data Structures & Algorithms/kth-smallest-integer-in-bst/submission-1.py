# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        """
        in-order traversal of tree
        """
        inorder = []
        def dfs(node):
            if not node:
                return

            left = dfs(node.left)
            inorder.append(node.val)
            right = dfs(node.right)
            
        
        dfs(root)
        return inorder[k - 1]