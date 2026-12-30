comparisons = 0

def merge_sort(arr):
    global comparisons

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        comparisons += 1

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

arr = [4.5, 2.1, 8.7, 1.3, 9.6, 3.2, 7.4, 5.8, 6.9, 0.5, 10.2, 2.8, 4.1, 8.3, 1.9]

print("Original array:", arr)
print("Sorted array:", merge_sort(arr))
print("Number of comparisons:", comparisons)
