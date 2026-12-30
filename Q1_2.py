def merge_sort(names):
    if len(names) <= 1:
        return names

    mid = len(names) // 2
    left = merge_sort(names[:mid])
    right = merge_sort(names[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i].lower() <= right[j].lower():
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

names = ["Rahul", "Ananya", "Kiran", "Deepak", "Sneha", "Arjun", "Meena"]

print("Original names:", names)
print("Alphabetical order:", merge_sort(names))
