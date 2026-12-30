from collections import deque

n = int(input("Enter number of vertices: "))
graph = {}

for i in range(n):
    graph[i] = list(map(int, input(f"Enter neighbors of {i}: ").split()))

start = int(input("Enter starting vertex: "))

visited = [False] * n
queue = deque([start])
visited[start] = True

print("BFS Traversal:", end=" ")

while queue:
    u = queue.popleft()
    print(u, end=" ")

    for v in graph[u]:
        if not visited[v]:
            visited[v] = True
            queue.append(v)
