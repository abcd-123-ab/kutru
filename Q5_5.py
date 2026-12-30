def knapsack_dp(weights, values, capacity):
    n = len(weights)
    dp = [0] * (capacity + 1)

    for i in range(n):
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], values[i] + dp[w - weights[i]])

    return dp[capacity]

def greedy_knapsack(weights, values, capacity):
    items = []

    for i in range(len(weights)):
        items.append((values[i] / weights[i], weights[i], values[i]))

    items.sort(reverse=True)

    total = 0

    for ratio, weight, value in items:
        if weight <= capacity:
            capacity -= weight
            total += value

    return total

weights = [10, 20, 30]
values = [60, 100, 120]
capacity = 50

dp_result = knapsack_dp(weights, values, capacity)
greedy_result = greedy_knapsack(weights, values, capacity)

print("Dynamic Programming result:", dp_result)
print("Greedy result:", greedy_result)
