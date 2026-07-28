class ListNode(object):
    def __init__(self,val=0,next=None):
        self.val =val
        self.next = next

#递归方式解决：反转a + linkb = 反转a
class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head == None or head.next == None:
            return head

        point = self.reverseList(head.next)
        head.next.next = head
        head.next = None
        return point

    def reverseList2(self,head):
        if head == None:
            return head
        store = None
        # 基本思路：store = None,val = head.next, head.next = store,
        while head != None:
            val = head.next
            head.next = store
            store = head
            head = val
        return store






