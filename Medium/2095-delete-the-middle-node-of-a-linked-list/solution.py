class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        ct = 0
        temp = head

        if head == None or head.next == None:
            return None

        while temp:
            temp = temp.next
            ct += 1

        n = ct // 2

        temp2 = head

        for i in range(n-1):
            temp2 = temp2.next

        temp2.next = temp2.next.next

        return head
