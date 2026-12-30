from collections import deque

n = int(input("Enter number of vertices: "))
graph = []

print("Enter adjacency matrix:")
for _ in range(n):
    graph.append(list(map(int, input().split())))

visited = [False] * n
queue = deque([0])
visited[0] = True

while queue:
    u = queue.popleft()

    for v in range(n):
        if graph[u][v] == 1 and not visited[v]:
            visited[v] = True
            queue.append(v)

if all(visited):
    print("Graph is connected")
else:
    print("Graph is not connected")
