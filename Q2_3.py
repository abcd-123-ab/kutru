def quick_sort(arr, low, high):
    if low < high:
        pivot = arr[high]
        print("Pivot:", pivot)

        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        p = i + 1

        print("Array:", arr)

        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)

arr = [42, 17, 89, 5, 63, 28, 94, 11, 76, 34, 51, 8, 69, 23, 97, 15, 37, 82, 3, 58]

print("Original array:", arr)
quick_sort(arr, 0, len(arr) - 1)
print("Sorted array:", arr)
