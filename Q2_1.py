def quick_sort(arr, low, high):
    if low < high:
        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        p = i + 1

        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)

arr = [45, 23, 67, 12, 89, 34, 10, 56]

print("Original array:", arr)
quick_sort(arr, 0, len(arr) - 1)
print("Sorted array:", arr)
