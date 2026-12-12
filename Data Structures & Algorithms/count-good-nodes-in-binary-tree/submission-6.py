# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        """
        root will always be a good node
        node will be good if its value is the largest (or equal) we've seen so far 
        
        def dfs(node, largest), returns the number of good nodes from node
            base case when node is none
        """

        def dfs(node, largest):
            if not node:
                return 0

            if node.val >= largest:
                return 1 + dfs(node.left, node.val) + dfs(node.right, node.val)
            return dfs(node.left, largest) + dfs(node.right, largest)
        
        return dfs(root, -101)