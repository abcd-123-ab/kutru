import heapq

def prim(graph, start=0):
    n = len(graph)
    visited = [False] * n
    min_heap = [(0, start, -1)]
    mst = []
    total = 0

    while min_heap:
        w, u, parent = heapq.heappop(min_heap)

        if visited[u]:
            continue

        visited[u] = True
        total += w

        if parent != -1:
            mst.append((parent, u, w))

        for v, weight in graph[u]:
            if not visited[v]:
                heapq.heappush(min_heap, (weight, v, u))

    return mst, total


graph = {
    0: [(1, 4), (2, 3)],
    1: [(0, 4), (2, 1), (3, 2)],
    2: [(0, 3), (1, 1), (3, 4)],
    3: [(1, 2), (2, 4), (4, 2)],
    4: [(3, 2)]
}

mst, cost = prim(graph)

print("Prim MST =", mst)
print("Total Cost =", cost)



# import heapq
# def prim(graph,start=0):
#     n = len(graph)
#     visited = [False]*n
#     min_heap = [(0,start,-1)]
#     mst=[]
#     total = 0
#     while min_heap:
#         w,u,parent = heapq.heappop(min_heap)
#         if visited[u]:
#             continue
#         visited[u] = True
#         total += w
#         if parent != -1:
#             mst.append((parent,u,w))

#         for v ,weight in graph[u]:
#             if not visited[v]:
#                 heapq.heappush(min_heap,(weight,v,u))
#     return mst,total
# graph={
#     0: [(1, 4), (2, 3)],
#     1: [(0, 4), (2, 1), (3, 2)],
#     2: [(0, 3), (1, 1), (3, 4)],
#     3: [(1, 2), (2, 4), (4, 2)],
#     4: [(3, 2)]
# }
# mst , cost = prim(graph)
# print("mst:",mst)
# print("total cost:",cost)