def investment_allocation(budget, costs, returns):
    investments = []

    for i in range(len(costs)):
        ratio = returns[i] / costs[i]
        investments.append((ratio, costs[i], returns[i], i + 1))

    investments.sort(reverse=True)

    total_return = 0

    print("Investment allocation:")

    for ratio, cost, ret, investment in investments:
        if budget == 0:
            break

        if cost <= budget:
            budget -= cost
            total_return += ret
            print("Investment", investment, ": 100%")
        else:
            fraction = budget / cost
            total_return += ret * fraction
            print("Investment", investment, ":", fraction * 100, "%")
            budget = 0

    return total_return

costs = [10000, 20000, 30000]
returns = [15000, 24000, 42000]
budget = 50000

print("Maximum return:", investment_allocation(budget, costs, returns))
