import sys
input = sys.stdin.readline
from collections import defaultdict
from heapq import heappush, heappop

N, M = map(int, input().split())
g = defaultdict(list)
for _ in range(M):
    a, b, c = map(int, input().split())
    g[a].append([c, b])
    g[b].append([c, a])
# print(g)

INF = int(5e7)+1
dist = [INF]*(N+1)
dist[1] = 0

heap = [[0, 1]]
while heap:
    cost, v = heappop(heap)
    for c, u in g[v]:
        new_cost = cost + c
        if dist[u] > new_cost:
            dist[u] = new_cost
            heappush(heap, [new_cost, u])

print(dist[N])