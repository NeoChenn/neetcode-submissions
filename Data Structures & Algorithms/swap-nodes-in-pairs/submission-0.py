# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        tmp = curr.next
        curr.next = prev
        prev.next = tmp
        curr = tmp.next
        prev = tmp
        """
        if not head or not head.next:
            return head
        res = head.next
        prev, curr = head, head.next
        while curr:
            tmp = curr.next
            curr.next = prev
            if not tmp:
                curr = None
                prev.next = None
            elif not tmp.next:
                prev.next = tmp
                curr = None
            else:
                prev.next = tmp.next
                curr = tmp.next
                prev = tmp       
        return res
        