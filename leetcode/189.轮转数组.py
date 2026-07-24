class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        k = k % n
        # 一行搞定，利用切片赋值
        nums[:] = nums[-k:] + nums[:-k] if k else nums

#经典算法：三次反转
'''
class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        k = k % n
        
        # 辅助函数：反转指定区间
        def reverse(start, end):
            while start < end:
                nums[start], nums[end] = nums[end], nums[start]
                start += 1
                end -= 1
        
        # 1. 反转整个数组
        reverse(0, n-1)
        # 2. 反转前 k 个
        reverse(0, k-1)
        # 3. 反转后 n-k 个
        reverse(k, n-1)'''