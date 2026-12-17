class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # 从字符串末尾向前走
        idx = len(s) - 1
        length = 0
        # 第一步：跳过末尾多余的空格
        while idx >= 0 and s[idx] == ' ':
            idx -= 1
        # 第二步：开始统计单词字符，直到碰到空格
        while idx >= 0 and s[idx] != ' ':
            length += 1
            idx -= 1
        return length

# 本地测试，提交力扣删掉下面
if __name__ == "__main__":
    sol = Solution()
    print(sol.lengthOfLastWord("Hello World"))          # 5
    print(sol.lengthOfLastWord(" fly me to the moon ")) # 4
    print(sol.lengthOfLastWord("luffy is still joyboy"))# 6
