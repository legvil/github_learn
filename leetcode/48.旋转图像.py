#顺时针旋转九十度矩阵，(x,y) -> (m-1-y,x)
#公式没问题，如何遍历？如何实现？
#将矩阵分为四个区块，对一个区块进行旋转遍历即可
#x，y，val m = (x,y),n=(m-1-y,x),那么 matrix(m-1-y,x)= m，m = n，n = (m-1-y,x)
class Solution(object):
    def rotate(self, matrix):
        n = len(matrix)
        # 计算需要处理的层数
        for i in range(n // 2):
            for j in range((n + 1) // 2):
                # 保存左上角的值
                temp = matrix[i][j]

                # 左下 -> 左上
                matrix[i][j] = matrix[n - 1 - j][i]
                # 右下 -> 左下
                matrix[n - 1 - j][i] = matrix[n - 1 - i][n - 1 - j]
                # 右上 -> 右下
                matrix[n - 1 - i][n - 1 - j] = matrix[j][n - 1 - i]
                # 左上 -> 右上
                matrix[j][n - 1 - i] = temp

        return matrix







