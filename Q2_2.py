def quick_sort(marks, low, high):
    if low < high:
        pivot = marks[high]
        i = low - 1

        for j in range(low, high):
            if marks[j] >= pivot:
                i += 1
                marks[i], marks[j] = marks[j], marks[i]

        marks[i + 1], marks[high] = marks[high], marks[i + 1]
        p = i + 1

        quick_sort(marks, low, p - 1)
        quick_sort(marks, p + 1, high)

marks = [78, 92, 65, 88, 56, 95, 72, 81]

print("Original marks:", marks)
quick_sort(marks, 0, len(marks) - 1)
print("Marks in descending order:", marks)
