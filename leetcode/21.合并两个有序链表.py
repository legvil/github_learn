#简单
class ListNode(object):
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next

#
class Solution(object):
    def mergeTwolists(self,list1,list2):
        if list1 == None:
            return list2
        elif list2 == None:
            return list1
        if list1.val >= list2.val:
            store = list2
            result = list2
            list2 = list2.next
        else:
            store = list1
            result = list1
            list1 = list1.next

        while list1 != None and list2 != None:
            if list1.val <= list2.val:
                result.next = list1
                list1 = list1.next
                result = result.next
            else:
                result.next = list2
                list2 = list2.next
                result = result.next

        if list1 != None:
            result.next = list1
        if list2 != None:
            result.next = list2

        return store




