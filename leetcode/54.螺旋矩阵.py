'''
螺旋矩阵，螺旋输出矩阵内所有元素
有一定规律，每一圈的规律是一样的，递归一样，第一遍遍历：[0,0]->[0,n-1]->[m-1,n-1]->[m-1,0]->[1,0]
第二遍：[1,1]
'''


class Solution(object):
    def spiralOrder(self, matrix):
        m = len(matrix)
        n = len(matrix[0])
        x, y = 0, 0
        result = list()
        while m > 0 and n > 0:

            for i in range(n - 1):
                result.append(matrix[x][y])
                y += 1
            if m == 1:
                result.append(matrix[x][y])
                break
            for i in range(m - 1):
                result.append(matrix[x][y])
                x += 1
            if n == 1:
                result.append(matrix[x][y])
                break
            for i in range(n - 1):
                result.append(matrix[x][y])
                y -= 1
            for i in range(m - 1):
                result.append(matrix[x][y])
                x -= 1
            x += 1
            y += 1
            m -= 2
            n -= 2
        return result


