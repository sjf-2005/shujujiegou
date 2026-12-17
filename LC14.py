from typing import List

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # 字符串数组为空，返回空串
        if not strs:
            return ""
        # 拿第一个字符串作为初始公共前缀
        pre = strs[0]
        # 遍历剩下所有字符串
        for s in strs[1:]:
            # 如果当前s不是以pre开头，就把pre删掉最后一个字符
            while not s.startswith(pre):
                pre = pre[:-1]
                # 前缀已经空了，直接返回
                if pre == "":
                    return ""
        return pre

# VS Code本地测试代码，提交力扣删掉下面这部分
if __name__ == "__main__":
    sol = Solution()
    print(sol.longestCommonPrefix(["flower","flow","flight"]))  # fl
    print(sol.longestCommonPrefix(["dog","racecar","car"]))     # 空
