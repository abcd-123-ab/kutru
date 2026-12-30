def kruskal(n, edges):
    parent = list(range(n))

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(a, b):
        parent[find(b)] = find(a)

    edges.sort()
    mst = []
    total = 0

    for w, u, v in edges:
        if find(u) != find(v):
            union(u, v)
            mst.append((u, v, w))
            total += w

    return mst, total


edges = [
    (4, 0, 1),
    (3, 0, 2),
    (1, 1, 2),
    (2, 1, 3),
    (4, 2, 3),
    (2, 3, 4)
]

mst, cost = kruskal(5, edges)

print("Kruskal MST =", mst)
print("Total Cost =", cost)





# def kruskal(n , edges):
#     parent = list(range(n))
#     def find(x):
#         if parent[x] != x:
#             parent[x] = find(parent[x])
#         return parent[x]
#     def union(a,b):
#         parent[find(b)] = find(a)
#     edges.sort()
#     mst=[]
#     total=0
#     for w,u,v in edges:
#         if find(u) != find(v):
#             union(u,v)
#             mst.append((u,v,w))
#             total += w
#     return mst,total
# edges = [
#     (4, 0, 1),
#     (3, 0, 2),
#     (1, 1, 2),
#     (2, 1, 3),
#     (4, 2, 3),
#     (2, 3, 4)
# ]
# mst,cost = kruskal(5 , edges)
# print("mst :", mst)
# print("total cost",cost)