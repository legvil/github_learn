class ListNode(object):
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next


class Solution(object):
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0)
        dummy.next = head

        first = dummy
        second = dummy

        # 先尝试移动n+1步，如果中途遇到None，说明n无效
        for i in range(n + 1):
            if first is None:
                # n超过了链表长度，不做任何删除
                return head
            first = first.next

        while first is not None:
            first = first.next
            second = second.next

        second.next = second.next.next
        return dummy.next







