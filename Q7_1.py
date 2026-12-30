from collections import deque

n = int(input("Enter number of vertices: "))
graph = []

print("Enter adjacency matrix:")
for _ in range(n):
    graph.append(list(map(int, input().split())))

start = int(input("Enter starting vertex: "))

visited = [False] * n
queue = deque([start])
visited[start] = True

print("BFS Traversal:", end=" ")

while queue:
    u = queue.popleft()
    print(u, end=" ")

    for v in range(n):
        if graph[u][v] == 1 and not visited[v]:
            visited[v] = True
            queue.append(v)
