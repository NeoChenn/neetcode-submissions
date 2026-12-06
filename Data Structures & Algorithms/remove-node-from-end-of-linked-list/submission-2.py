# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        def recursion(node):
            if not node:
                return 1
            
            count = recursion(node.next)
            if count == n + 1:
                node.next = node.next.next
            return count + 1
        if recursion(head) == n + 1:
            return head.next
        return head