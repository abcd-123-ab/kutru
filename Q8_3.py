def dfs(u, parent):
    visited[u] = True

    for v in graph[u]:
        if not visited[v]:
            if dfs(v, u):
                return True
        elif v != parent:
            return True

    return False

n = int(input("Enter number of vertices: "))
graph = {}

for i in range(n):
    graph[i] = list(map(int, input(f"Enter neighbors of {i}: ").split()))

visited = [False] * n
cycle = False

for i in range(n):
    if not visited[i]:
        if dfs(i, -1):
            cycle = True
            break

if cycle:
    print("Graph contains a cycle")
else:
    print("Graph does not contain a cycle")
