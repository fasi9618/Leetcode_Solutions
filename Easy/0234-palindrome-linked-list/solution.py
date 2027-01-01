
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        s = head
        f = head

        while f and f.next:
            s = s.next
            f = f.next.next

        curr = s
        prev = None

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        temp = head

        while prev:
            if temp.val != prev.val:
                return False

            temp = temp.next
            prev = prev.next

        return True
