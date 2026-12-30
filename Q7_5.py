from collections import deque

graph = {
    "Delhi": ["Agra", "Jaipur"],
    "Agra": ["Delhi", "Lucknow"],
    "Jaipur": ["Delhi", "Ahmedabad"],
    "Lucknow": ["Agra", "Patna"],
    "Ahmedabad": ["Jaipur", "Mumbai"],
    "Patna": ["Lucknow", "Kolkata"],
    "Mumbai": ["Ahmedabad", "Pune"],
    "Kolkata": ["Patna"],
    "Pune": ["Mumbai"]
}

source = input("Enter source city: ")
destination = input("Enter destination city: ")

queue = deque([source])
parent = {source: None}

while queue:
    city = queue.popleft()

    if city == destination:
        break

    for next_city in graph[city]:
        if next_city not in parent:
            parent[next_city] = city
            queue.append(next_city)

if destination not in parent:
    print("No route found")
else:
    path = []
    city = destination

    while city is not None:
        path.append(city)
        city = parent[city]

    path.reverse()
    print("Shortest Route:", " -> ".join(path))
    print("Number of routes:", len(path) - 1)
