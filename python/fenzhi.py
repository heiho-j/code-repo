import time

def merge(arr, left, mid, right):
    temp = []
    i = left
    j = mid + 1
    while i <= mid and j <= right:
        if arr[i] <= arr[j]:
            temp.append(arr[i])
            i += 1
        else:
            temp.append(arr[j])
            j += 1
    while i <= mid:
        temp.append(arr[i])
        i += 1
    while j <= right:
        temp.append(arr[j])
        j += 1
    for k in range(len(temp)):
        arr[left + k] = temp[k]

def merge_sort(arr, left=None, right=None):
    if left is None and right is None:
        left = 0
        right = len(arr) - 1
    if left >= right:
        return
    mid = (left + right) // 2
    merge_sort(arr, left, mid)
    merge_sort(arr, mid + 1, right)
    merge(arr, left, mid, right)

def partition(arr, left, right):
    mid = (left + right) // 2
    if arr[mid] < arr[left]:
        arr[left], arr[mid] = arr[mid], arr[left]
    if arr[right] < arr[left]:
        arr[left], arr[right] = arr[right], arr[left]
    if arr[right] < arr[mid]:
        arr[mid], arr[right] = arr[right], arr[mid]
    pivot = arr[left]
    i = left + 1
    j = right
    while i <= j:
        while i <= j and arr[i] <= pivot:
            i += 1
        while i <= j and arr[j] > pivot:
            j -= 1
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
    arr[left], arr[j] = arr[j], arr[left]
    return j

def quick_sort(arr, left=None, right=None):
    if left is None and right is None:
        left = 0
        right = len(arr) - 1
    if left < 0 or right >= len(arr) or left >= right:
        return
    pivot_idx = partition(arr, left, right)
    quick_sort(arr, left, pivot_idx - 1)
    quick_sort(arr, pivot_idx + 1, right)

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

if __name__ == "__main__":
    test_arr1 = [3,1,4,1,5,9,2,6]
    test_arr2 = [3,1,4,1,5,9,2,6]
    sorted_arr = [1,1,2,3,4,5,6,9]
    target1 = 5
    target2 = 10
    large_arr = [i for i in range(10000, 0, -1)]

    print("===== 归并排序测试 =====")
    start_time = time.time()
    merge_sort(test_arr1)
    merge_time = (time.time() - start_time) * 1000
    print(f"排序前: [3,1,4,1,5,9,2,6]")
    print(f"排序后: {test_arr1}")
    print(f"运行时间: {merge_time:.4f} ms")

    print("\n===== 快速排序测试 =====")
    start_time = time.time()
    quick_sort(test_arr2)
    quick_time = (time.time() - start_time) * 1000
    print(f"排序前: [3,1,4,1,5,9,2,6]")
    print(f"排序后: {test_arr2}")
    print(f"运行时间: {quick_time:.4f} ms")

    print("\n===== 二分查找测试 =====")
    start_time = time.time()
    res1 = binary_search(sorted_arr, target1)
    bs_time1 = (time.time() - start_time) * 1000
    print(f"有序数组: {sorted_arr}")
    print(f"查找目标 {target1}，索引: {res1}，运行时间: {bs_time1:.4f} ms")

    start_time = time.time()
    res2 = binary_search(sorted_arr, target2)
    bs_time2 = (time.time() - start_time) * 1000
    print(f"查找目标 {target2}，索引: {res2}，运行时间: {bs_time2:.4f} ms")

    print("\n===== 大规模数据测试 =====")
    large_arr_merge = large_arr.copy()
    start_time = time.time()
    merge_sort(large_arr_merge)
    large_merge_time = (time.time() - start_time) * 1000
    print(f"归并排序（n=10000）运行时间: {large_merge_time:.4f} ms")

    large_arr_quick = large_arr.copy()
    start_time = time.time()
    quick_sort(large_arr_quick)
    large_quick_time = (time.time() - start_time) * 1000
    print(f"快速排序（n=10000）运行时间: {large_quick_time:.4f} ms")

    start_time = time.time()
    res3 = binary_search(large_arr_merge, 5000)
    large_bs_time = (time.time() - start_time) * 1000
    print(f"二分查找（n=10000，目标5000）索引: {res3}，运行时间: {large_bs_time:.4f} ms")