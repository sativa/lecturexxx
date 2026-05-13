def quick_sort(arr):
    """
    快速排序算法：一种动态排序算法，可以高效地对数组进行排序。
    时间复杂度：平均 O(n log n)，最坏 O(n^2)
    空间复杂度：O(log n)（递归栈）
    """
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# 测试代码
if __name__ == "__main__":
    test_array = [3, 6, 8, 10, 1, 2, 1]
    print("原始数组:", test_array)
    sorted_array = quick_sort(test_array)
    print("排序后数组:", sorted_array)



