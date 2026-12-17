class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len(s)
        # 构建next数组
        def getNext(p):
            m = len(p)
            next_arr = [0] * m
            j = 0
            for i in range(1, m):
                while j > 0 and p[i] != p[j]:
                    j = next_arr[j - 1]
                if p[i] == p[j]:
                    j += 1
                next_arr[i] = j
            return next_arr
        
        next_arr = getNext(s)
        # 最小循环节长度 = n - next_arr[-1]
        cycle = n - next_arr[-1]
        # 总长度可以被循环节整除，说明是重复子串构成
        if next_arr[-1] != 0 and n % cycle == 0:
            return True
        return False

# 本地测试，提交力扣删掉下面
if __name__ == "__main__":
    sol = Solution()
    print(sol.repeatedSubstringPattern("abab"))          # True
    print(sol.repeatedSubstringPattern("aba"))           # False
    print(sol.repeatedSubstringPattern("abcabcabcabc"))  # True
