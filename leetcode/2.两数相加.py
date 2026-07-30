class ListNode(object):
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next

class Solution(object):
    def addTwoNumbers(self,l1,l2):
        upper = 0
        store = l1
        while l1 != None and l2 != None:
            a,b = l1.val,l2.val
            now = (a+b+upper)%10
            upper = (a+b)//10
            l1.val = now
            l1= l1.next
            l2 = l2.next
        if l1 != None:
            while upper != 0 and l1 != None:
                a = l1.val
                l1.val = (a+upper)%10
                upper = (a+upper)//10
                l1 = l1.next
        if l2 != None:
            l1.next = l2
            l1 = l1.next
            while upper != 0 and l1 != None:
                a = l1.val
                l1.val = (a+upper)%10
                upper = (a+upper)//10
                l1 = l1.next
        if upper != 0:
            intel = ListNode(val= upper)
            l1.next = intel

        return store




