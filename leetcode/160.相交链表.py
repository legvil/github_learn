# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

'''
力扣上有一种更加聪明的方法，使用双指针p1，p2同步遍历长度分别为a+c和b+c的链表，c为相交部分，当到达尽头，两个指针再从
对手的链表开始继续遍历，也就是说二者都同时遍历a+b+c之后，便会再c相交部分开头相遇。
'''
class Solution(object):
    def getIntersectionNode(self, headA, headB):
        """
        :type head1, head1: ListNode
        :rtype: ListNode
        """
        hashtable = set()
        while headA != None:
            hashtable.add(headA)
            headA = headA.next
        while headB != None:
            if headB in hashtable:
                return headB
            else:
                headB = headB.next
        return None
