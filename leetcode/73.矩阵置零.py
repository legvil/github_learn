'''
原地将矩阵0元素所在行和列置零
想法一：直接存储所有零元素所在行列，统一置零，需要两次遍历矩阵
'''
class Solution(object):
    def setZero(self,matrix):
        m = len(matrix)
        n = len(matrix[0])
        for i in range(m):