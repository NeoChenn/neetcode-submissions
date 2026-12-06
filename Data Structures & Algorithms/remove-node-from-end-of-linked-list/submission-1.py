# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        Method 1 O(n) Time complexity:
        First traversal until the end to find length of linked list
        second traversal to n + 1, and point to .next.next

        Edge cases:
        n == len(linked list). Return head.next

        
        Method 2 O(n) Time AND Space complexity:
        Recursively. Function returns node for parent to .next to
        Keep track of a separate count before returning. If count == n, return .next node 
        """

        dummy = head
        length = 0
        while dummy:
            length += 1
            dummy = dummy.next

        if n == length:
            return head.next
        
        curr = head
        for i in range(length - (n + 1)):
            curr = curr.next
        curr.next = curr.next.next
        return head