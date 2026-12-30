def dfs(u):
    visited[u] = True

    for v in graph[u]:
        if not visited[v]:
            dfs(v)

n = int(input("Enter number of vertices: "))
graph = {}

for i in range(n):
    graph[i] = list(map(int, input(f"Enter neighbors of {i}: ").split()))

visited = [False] * n
dfs(0)

if all(visited):
    print("Graph is connected")
else:
    print("Graph is not connected")
