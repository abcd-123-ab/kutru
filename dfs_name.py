def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()

    print("Visiting:", start)

    visited.add(start)
    print("Visited:", visited)

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A'],
    'D': ['B'],
    'E': ['B']
}

print("DFS Traversal:")
dfs(graph, 'A')

print("\nFinal DFS Answer: A B D E C")