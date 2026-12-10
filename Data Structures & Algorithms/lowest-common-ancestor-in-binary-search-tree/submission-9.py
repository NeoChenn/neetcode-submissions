# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        if current node is one and the other has been found further down, return current node
        If one is greater and the other is smaller, return current node
        if both smaller, go to node.left
        if both bigger, go to node.right
        """
        def dfs(node):
            if not node:
                return None
            

            if (p.val < node.val and q.val > node.val) or (q.val < node.val and p.val > node.val):
                return node
            if p.val < node.val and q.val < node.val:
                return dfs(node.left)
            if p.val > node.val and q.val > node.val:
                return dfs(node.right)
            
            return node

        return dfs(root)