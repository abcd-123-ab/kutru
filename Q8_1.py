def dfs(u):
    visited[u] = True
    print(u, end=" ")

    for v in range(n):
        if graph[u][v] == 1 and not visited[v]:
            dfs(v)

n = int(input("Enter number of vertices: "))
graph = []

print("Enter adjacency matrix:")
for _ in range(n):
    graph.append(list(map(int, input().split())))

start = int(input("Enter starting vertex: "))
visited = [False] * n

print("DFS Traversal:", end=" ")
dfs(start)
