##直接插入排序
class DirectInsertionSort:
    def __init__(self, arr):
        # 复制原数组，避免修改外部数据
        self.arr = arr.copy()

    def sort(self):
        # 从第 2 个元素开始，下标 0 默认已经有序
        for i in range(1, len(self.arr)):
            # 保存当前待插入元素
            temp = self.arr[i]
            j = i - 1

            # 从后向前查找插入位置
            # 如果前面的元素大于 temp，就向后移动
            while j >= 0 and self.arr[j] > temp:
                self.arr[j + 1] = self.arr[j]
                j -= 1

            # j + 1 就是 temp 的最终位置
            self.arr[j + 1] = temp

        return self.arr

    def print_arr(self):
        print("直接插入排序结果：", self.arr)



##折半插入排序
class BinaryInsertionSort:
    def __init__(self, arr):
        self.arr = arr.copy()

    def sort(self):
        for i in range(1, len(self.arr)):
            temp = self.arr[i]

            # 在已排序区间 [0, i - 1] 中二分查找
            left = 0
            right = i - 1

            while left <= right:
                mid = (left + right) // 2

                if self.arr[mid] > temp:
                    # 中间元素更大，插入位置在左侧
                    right = mid - 1
                else:
                    # 中间元素小于等于 temp，插入位置在右侧
                    # 这样可以保证排序稳定
                    left = mid + 1

            # left 就是插入位置
            insert_pos = left

            # 将 insert_pos 到 i - 1 的元素整体后移
            j = i - 1
            while j >= insert_pos:
                self.arr[j + 1] = self.arr[j]
                j -= 1

            # 插入当前元素
            self.arr[insert_pos] = temp

        return self.arr

    def print_arr(self):
        print("折半插入排序结果：", self.arr)



##希尔排序
class ShellSort:
    def __init__(self, arr):
        self.arr = arr.copy()

    def sort(self):
        n = len(self.arr)

        # 初始增量取数组长度的一半
        gap = n // 2

        # 不断缩小增量
        while gap > 0:
            # 对每个分组进行直接插入排序
            # i 从 gap 开始，因为每组前 gap 个元素分别是各组的第一个元素
            for i in range(gap, n):
                temp = self.arr[i]
                j = i - gap

                # 在当前分组中向前比较
                while j >= 0 and self.arr[j] > temp:
                    self.arr[j + gap] = self.arr[j]
                    j -= gap

                self.arr[j + gap] = temp

            # 缩小增量
            gap //= 2

        return self.arr

    def print_arr(self):
        print("希尔排序结果：", self.arr)



##调度使用
if __name__ == "__main__":
    data = [49, 38, 65, 97, 76, 13, 27, 49]

    print("原始数组：", data)
    print()

    # 直接插入排序
    direct = DirectInsertionSort(data)
    direct.sort()
    direct.print_arr()

    # 折半插入排序
    binary = BinaryInsertionSort(data)
    binary.sort()
    binary.print_arr()

    # 希尔排序
    shell = ShellSort(data)
    shell.sort()
    shell.print_arr()
