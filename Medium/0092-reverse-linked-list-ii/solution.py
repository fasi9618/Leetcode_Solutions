# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy = ListNode(-1)
        dummy.next = head

        leftprev = dummy
        curr = head

        for i in range(left-1):
            leftprev = curr
            curr = curr.next

        
        prev = None

        for i in range(right-left+1):
            nxt = curr.next
            
            curr.next = prev
            prev = curr
            curr = nxt

        leftprev.next.next = curr
        leftprev.next = prev

        return dummy.next
        

 





