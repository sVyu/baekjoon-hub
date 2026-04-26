import sys
input = sys.stdin.readline
from collections import defaultdict
from heapq import heappush, heappop

def go(heap, X, g, visited, dist, check):
    while heap:
        val, v = heappop(heap)
        if v == X and check:
            return val

        if not visited[v]:
            visited[v] = True
            dist[v] = val
            # print(visited, v, check)

            for val_u, u in g[v]:
                if not visited[u]:
                    heappush(heap, [val+val_u, u])

def solve():
    N, M, X = map(int, input().split())
    g = defaultdict(list)
    for _ in range(M):
        a, b, c = map(int, input().split())
        g[a].append([c, b])

    dist_go = [0]*(N+1)

    INF = int(1e7)
    for i in range(N+1):
        heap = []
        heappush(heap, [0, i])
        dist_go[i] = go(heap, X, g, [False]*(N+1), [INF]*(N+1), True)
    # print(dist_go)

    dist_back = [INF]*(N+1)
    heap = []
    heappush(heap, [0, X])
    go(heap, X, g, [False]*(N+1), dist_back, False)
    # print(dist_back)

    ans = 0
    for i in range(1, N+1):
        ans = max(ans, dist_go[i]+dist_back[i])
    print(ans)

solve()