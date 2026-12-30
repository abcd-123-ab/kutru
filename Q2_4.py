def quick_sort(prices, low, high):
    if low < high:
        pivot = prices[high]
        i = low - 1

        for j in range(low, high):
            if prices[j] <= pivot:
                i += 1
                prices[i], prices[j] = prices[j], prices[i]

        prices[i + 1], prices[high] = prices[high], prices[i + 1]
        p = i + 1

        quick_sort(prices, low, p - 1)
        quick_sort(prices, p + 1, high)

prices = [499.99, 1299.50, 249.75, 799.00, 159.99, 999.99, 349.50]

print("Original prices:", prices)
quick_sort(prices, 0, len(prices) - 1)
print("Sorted prices:", prices)
