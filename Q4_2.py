def fractional_knapsack(weights, values, capacity):
    items = [(values[i] / weights[i], weights[i], values[i]) for i in range(len(weights))]
    items.sort(reverse=True)

    total_value = 0

    for ratio, weight, value in items:
        if capacity >= weight:
            capacity -= weight
            total_value += value
        else:
            total_value += ratio * capacity
            break

    return total_value

weights = [10, 20, 30]
values = [60, 100, 120]
capacity = 50

maximum_profit = fractional_knapsack(weights, values, capacity)

print("Maximum profit:", maximum_profit)
