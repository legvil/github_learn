#判断链表是否有环
#感觉学到过，假装链表分为两部分a，b，b部分循环，指针i每次走一步，指针j一次走2步
#j比a走得快，那么如果有环，j一定能追上i
class Solution(object):
    def hasCycle(self,head):
        if head != None and head.next != None:
            point1 = head
            point2 = head.next
            while point2 != None and point2.next != None:
                if point2 == point1:
                    return True
                point2 = point2.next
                if point2 == point1:
                    return True
                point2 = point2.next
                point1 = point1.next
                if point2 == point1:
                    return True
            return False

        else:
            return False
