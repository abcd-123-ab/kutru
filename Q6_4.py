def matrix_chain(p):
    n = len(p) - 1
    dp = [[0] * n for _ in range(n)]
    split = [[0] * n for _ in range(n)]

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')

            for k in range(i, j):
                cost = dp[i][k] + dp[k + 1][j] + p[i] * p[k + 1] * p[j + 1]

                if cost < dp[i][j]:
                    dp[i][j] = cost
                    split[i][j] = k

    def show(i, j):
        if i == j:
            return "A" + str(i + 1)
        k = split[i][j]
        return "(" + show(i, k) + " x " + show(k + 1, j) + ")"

    return dp[0][n - 1], show(0, n - 1)

n = int(input("Enter number of matrices: "))
p = list(map(int, input("Enter dimensions: ").split()))

if len(p) != n + 1:
    print("Invalid dimensions")
else:
    cost, order = matrix_chain(p)
    print("Optimal Parenthesization:", order)
    print("Minimum Scalar Multiplications:", cost)
