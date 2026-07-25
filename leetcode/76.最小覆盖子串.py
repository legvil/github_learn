from collections import Counter, defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # 特殊情况处理
        if not s or not t:
            return ""

        # need: t 中所需字符及其个数
        # window: 当前窗口中各字符的计数
        need = Counter(t)
        window = defaultdict(int)

        # 所需的不同字符数
        required = len(need)
        # formed: 当前窗口中，已满足 need 中个数要求的字符种类数
        formed = 0

        # 左右指针
        left = 0
        # (窗口长度, 左边界, 右边界)
        ans = (float("inf"), None, None)

        for right, cha in enumerate(s):
            # 1. 扩大窗口：右指针右移
            window[cha] += 1

            # 如果当前字符是 t 中需要的，且个数刚好满足要求
            if cha in need and window[cha] == need[cha]:
                formed += 1

            # 2. 当窗口已覆盖 t 中所有字符时，尝试收缩左边界
            while left <= right and formed == required:
                # 更新最短子串信息
                if right - left + 1 < ans[0]:
                    ans = (right - left + 1, left, right)

                # 收缩左边界：left 字符即将移出窗口
                left_char = s[left]
                window[left_char] -= 1

                # 如果移除的字符是所需字符，且移除后不满足个数要求
                if left_char in need and window[left_char] < need[left_char]:
                    formed -= 1

                left += 1

        # 3. 返回结果
        return "" if ans[0] == float("inf") else s[ans[1] : ans[2] + 1]