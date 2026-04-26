import sys
input = sys.stdin.readline

INF = float("inf")

def bellman_ford(N, edges, dist):
    for i in range(N):
        for start, end, d in edges:
            if dist[start] != INF and dist[end] > dist[start]+d:
                if i == N-1:
                    return -1
                dist[end] = dist[start]+d

    return dist[2:]

def solve():
    N, M = map(int, input().split())
    edges = [list(map(int, input().split())) for _ in range(M)]

    dist = [INF]*(N+1)
    dist[1] = 0
    # print(dist)

    res = bellman_ford(N, edges, dist)
    if res == -1:
        print(-1)
    else:
        for i in res:
            print(i) if i != INF else print(-1)

solve()