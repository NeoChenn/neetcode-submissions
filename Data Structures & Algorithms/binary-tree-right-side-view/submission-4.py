# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        """
        root is always visible from the right side
        at every "level", there will be ONE visible node, the right-most one.
        do BFS
        """
        res = [] #visible node's values 
        if not root:
            return res
        q = deque([root])
        while q:
            levelSize = len(q)
            for i in range(len(q)):
                curr = q.popleft()
                if i == levelSize - 1:
                    res.append(curr.val)
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
        return res