class Solution:
    def removeNthFromEnd(self, head, n):
        ct = 0
        temp = head
        temp2 = head

        while temp:
            ct += 1
            temp = temp.next

        if ct == n:
            return head.next

        for i in range(ct - n - 1):
            temp2 = temp2.next

        temp2.next = temp2.next.next

        return head
