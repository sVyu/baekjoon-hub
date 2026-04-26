import sys
input = sys.stdin.readline
# INF = float("inf")

def bellman_ford(N, dist, edges):
    for i in range(N):
        for S, E, T in edges:
            # if dist[S] != INF and dist[E] > dist[S] + T:
            if dist[E] > dist[S] + T:
                if i == N-1:
                    return "YES"
                dist[E] = dist[S] + T

    return "NO"

def solve():
    for _ in range(int(input())):
        N, M, W = map(int, input().split())

        # dist = [INF]*(N+1)
        dist = [0]*(N+1)
        edges = []
        for _ in range(M):
            S, E, T = map(int, input().split())
            edges.append([S, E, T])
            edges.append([E, S, T])

        for _ in range(W):
            S, E, T = map(int, input().split())
            edges.append([S, E, -T])

        # dist[1] = 0
        print(bellman_ford(N, dist, edges))

solve()