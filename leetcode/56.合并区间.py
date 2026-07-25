class Solution(object):
    def merge(self, intervals):
        if not intervals:
            return []

        intervals.sort()
        result = [intervals[0]]  # 直接初始化结果列表

        for start, end in intervals[1:]:
            # 如果当前区间与最后一个合并区间重叠
            if start <= result[-1][1]:
                # 合并：更新最后一个区间的右端点
                result[-1][1] = max(result[-1][1], end)
            else:
                # 不重叠：直接加入
                result.append([start, end])

        return result