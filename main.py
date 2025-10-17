import bisect # Бинарный поиск



# Бинарный поиск (Простой)
# ==========================================

# 1
arr = [1,4,7,12,13,15,17,21]
x = 7
index = bisect.bisect_right(arr, x)

# 2
def binary_search(arr: list[int], target: int):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid  = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
binary_search([1,4,7,12,13,15,17,21], 7)

# Сортировка пузырем
# ==========================================
def bubble_sort(arr):
    for i in range(len(arr) - 1):
        for j in range(len(arr) -i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                
    return arr
print(bubble_sort([12,5,17,9,1]))


