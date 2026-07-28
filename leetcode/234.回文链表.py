#用O(n)时间复杂度和o(1)空间复杂度的方法
#判断回文：长度为n的链表，(1-n//2)和(n//2-n)
#方法：先遍历一遍链表得长度，再遍历前一部分，反转，再比较
class Solution(object):
    def isPalindrome(self,head):
        len = 0
        point1 = head
        while point1 != None:
            point1 = point1.next
            len += 1
        len2 = len //2
        i = 0
        #反转链表
        store = None
        while i < len2:
            val = head.next
            head.next = store
            store = head
            head = val
            i += 1
        if len % 2 == 1:
            head = head.next
        for i in range(len2):
            if head.val != store.val:
                return False
            head = head.next
            store = store.next
        return True





