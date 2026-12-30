def fractional_knapsack(weights, values, capacity):
    items = []

    for i in range(len(weights)):
        ratio = values[i] / weights[i]
        items.append((ratio, weights[i], values[i], i + 1))

    items.sort(reverse=True)

    total_value = 0

    print("Item selection:")

    for ratio, weight, value, item in items:
        if capacity == 0:
            break

        if weight <= capacity:
            capacity -= weight
            total_value += value
            print("Item", item, ": 100%")
        else:
            fraction = capacity / weight
            total_value += value * fraction
            print("Item", item, ":", fraction * 100, "%")
            capacity = 0

    return total_value

weights = [10, 20, 30]
values = [60, 100, 120]
capacity = 50

print("Maximum value:", fractional_knapsack(weights, values, capacity))
