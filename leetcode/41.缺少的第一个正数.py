'''
寻找缺失的第一个整数，由于数组大小为n，也就是说，除开1-n所有数都在的情况
最小数一定在1-n之间。
问题要求我们使用空间复杂度O（1）的方法，那么我们可以利用数组本身具备的索引
首先，所有在1-n之外的数对我们无意义，可以将他们统一赋值，为什么要统一赋值？
因为我们要用到数组本身具备的索引来判断数组中缺少那个数，如何判断，肯定
需要用到数组中的值来判断，答案用简单的判断符号：值的正负
那么我们肯定要首先将所有的数组值改为正或负，故对所有负值赋值为正值n+1
然后便于实现下一步
'''


class Solution(object):
    def firstMissingPositive(self, nums):
        n = len(nums)
        point = 0
        for i in range(n):
            if nums[i] <= 0:
                nums[i] = n + 1
        for i in range(n):
            point = abs(nums[i])
            if point < n + 1 and nums[point - 1] > 0:
                nums[point - 1] = -nums[point - 1]
        for i in range(n):
            if nums[i] > 0:
                return i + 1

        return n + 1





