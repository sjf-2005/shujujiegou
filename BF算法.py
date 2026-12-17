def bf(main_str, pattern):
    # main_str：主串（长的那个），pattern：模式串（要找的短串）
    i = 0  # i：主串的下标
    j = 0  # j：模式串的下标
    len_main = len(main_str)
    len_pat = len(pattern)

    while i < len_main and j < len_pat:
        if main_str[i] == pattern[j]:
            # 当前字符相等，两个指针一起往后走
            i += 1
            j += 1
        else:
            # 字符不匹配！暴力回溯
            i = i - j + 1
            j = 0
    # 退出循环后，判断是不是全部匹配完了
    if j == len_pat:
        # 匹配成功，返回起始下标
        return i - j
    else:
        # 没找到，返回-1
        return -1


# 测试
if __name__ == "__main__":
    s = "ababcabcacbab"
    p = "abcac"
    res = bf(s, p)
    if res != -1:
        print(f"匹配成功，起始位置：{res}")
    else:
        print("没有找到")






def get_next(pattern):
    m = len(pattern)
    next_arr = [-1] * m
    k = -1
    j = 0
    while j < m - 1:
        if k == -1 or pattern[j] == pattern[k]:
            j += 1
            k += 1
            next_arr[j] = k
        else:
            k = next_arr[k]
    return next_arr

def kmp(main_str, pattern):
    n = len(main_str)
    m = len(pattern)
    if m == 0:
        return 0
    next_arr = get_next(pattern)
    i = 0   # 主串指针：全程不回退！
    j = 0   # 模式串指针，靠next跳转
    while i < n and j < m:
        if j == -1 or main_str[i] == pattern[j]:
            i += 1
            j += 1
        else:
            # 失配，j跳next，i不动！重点！
            j = next_arr[j]
    if j == m:
        return i - j
    else:
        return -1

# 测试：主串找 abcac
if __name__ == "__main__":
    s = "ababcabcacbab"
    p = "abcac"
    pos = kmp(s, p)
    if pos != -1:
        print(f"匹配成功，起始下标：{pos}")
    else:
        print("未找到")
