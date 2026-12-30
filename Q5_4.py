def resource_allocation(resources, profits, capacity):
    n = len(resources)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for r in range(capacity + 1):
            if resources[i - 1] <= r:
                dp[i][r] = max(
                    profits[i - 1] + dp[i - 1][r - resources[i - 1]],
                    dp[i - 1][r]
                )
            else:
                dp[i][r] = dp[i - 1][r]

    selected = []
    r = capacity

    for i in range(n, 0, -1):
        if dp[i][r] != dp[i - 1][r]:
            selected.append(i)
            r -= resources[i - 1]

    selected.reverse()

    print("Selected resources:", selected)
    print("Maximum profit:", dp[n][capacity])

resources = [2, 3, 4, 5]
profits = [3, 4, 5, 6]
capacity = 8

resource_allocation(resources, profits, capacity)
