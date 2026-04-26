import sys
input = sys.stdin.readline
from collections import defaultdict, deque

def solve():
    N, M = map(int, input().split())
    g = defaultdict(list)
    for _ in range(N-1):
        a, b, c = map(int, input().split())
        g[a].append([b, c])
        g[b].append([a, c])

    for _ in range(M):
        a, b = map(int, input().split())
        if a == b:
            print(0)
            continue

        q = deque([[a, 0]])
        visited = [False]*(N+1)
        visited[a] = True

        while q:
            v, d = q.popleft()
            for next_v, next_d in g[v]:
                if next_v == b:
                    print(d + next_d)
                    break

                if not visited[next_v]:
                    visited[next_v] = True
                    q.append([next_v, d + next_d])

solve()