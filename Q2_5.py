def quick_sort(chars, low, high):
    if low < high:
        pivot = chars[high]
        i = low - 1

        for j in range(low, high):
            if chars[j].lower() <= pivot.lower():
                i += 1
                chars[i], chars[j] = chars[j], chars[i]

        chars[i + 1], chars[high] = chars[high], chars[i + 1]
        p = i + 1

        quick_sort(chars, low, p - 1)
        quick_sort(chars, p + 1, high)

chars = list("QUICKSORT")

print("Original characters:", chars)
quick_sort(chars, 0, len(chars) - 1)
print("Alphabetical order:", chars)
