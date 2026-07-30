#环形链表，要求找到环形链的入口位置。
#环形链表a+b,那么a + nb 要找到a段的长度。
#首先，x，y都只走过一段a后，开始再b中循环。b-a
#哈希表？
#还是快慢指针，只不过中间的计算有点难想
class ListNode(object):
    def __init__(self,x):
        self.val = x
        self.next = None

class Solution(object):
    def detectCycle(self,head):
        point = head
        hashtable = set()
        while point != None:
            if point in hashtable:
                return point
            hashtable.add(point)
            point = point.next
        return None