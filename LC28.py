class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n = len(haystack)
        m = len(needle)
        # i：主串匹配起始位置
        for i in range(n - m + 1):
            j = 0
            # 逐个字符对比
            while j < m and haystack[i + j] == needle[j]:
                j += 1
            # j走完模式串，全部匹配成功
            if j == m:
                return i
        # 匹配失败
        return -1

# 本地测试，提交力扣删掉下面
if __name__ == "__main__":
    sol = Solution()
    print(sol.strStr("sadbutsad", "sad"))   # 0
    print(sol.strStr("leetcode", "leeto"))  # -1
