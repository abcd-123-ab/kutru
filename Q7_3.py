from collections import deque

n = int(input("Enter number of vertices: "))
graph = {}

for i in range(n):
    graph[i] = list(map(int, input(f"Enter neighbors of {i}: ").split()))

start = int(input("Enter source vertex: "))
target = int(input("Enter destination vertex: "))

visited = [False] * n
parent = [-1] * n
queue = deque([start])
visited[start] = True

while queue:
    u = queue.popleft()

    for v in graph[u]:
        if not visited[v]:
            visited[v] = True
            parent[v] = u
            queue.append(v)

path = []

if not visited[target]:
    print("No path exists")
else:
    current = target

    while current != -1:
        path.append(current)
        current = parent[current]

    path.reverse()
    print("Shortest Path:", " -> ".join(map(str, path)))
    print("Distance:", len(path) - 1)
