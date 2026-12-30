def fractional_knapsack(weights, values, capacity):
    items = []

    for i in range(len(weights)):
        ratio = values[i] / weights[i]
        items.append((ratio, weights[i], values[i], i + 1))

    items.sort(reverse=True)

    total_value = 0

    print("Item\tWeight\tValue\tRatio\tSelected")

    for ratio, weight, value, item in items:
        if capacity == 0:
            break

        if weight <= capacity:
            capacity -= weight
            total_value += value
            selected = 1
        else:
            selected = capacity / weight
            total_value += value * selected
            capacity = 0

        print(item, "\t", weight, "\t", value, "\t", round(ratio, 2), "\t", round(selected, 2))

    print("Maximum value:", total_value)

weights = [10, 20, 30]
values = [60, 100, 120]
capacity = 50

fractional_knapsack(weights, values, capacity)
