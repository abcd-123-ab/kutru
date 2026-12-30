def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    print("DP Table:")
    for row in dp:
        print(row)

    print("Maximum profit:", dp[n][capacity])

weights = [1, 2, 3]
values = [10, 15, 40]
capacity = 6

knapsack(weights, values, capacity)
