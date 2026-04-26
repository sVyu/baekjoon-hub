import sys
input = sys.stdin.readline
from collections import deque

def bfs(g, u, visited):
    visited[u] = True
    q = deque([u])

    cnt = 1
    while q:
        v = q.popleft()
        for u in g[v]:
            if not visited[u]:
                visited[u] = True
                cnt += 1
                q.append(u)

    return cnt

def solve():
    N, M = map(int, input().split())
    g = [list() for _ in range(N+1)]
    for _ in range(M):
        A, B = map(int, input().split())
        g[B].append(A)
    # print(g)

    ans = [0] * (N+1)
    for i in range(1, N+1):
        ans[i] = bfs(g, i, [False] * (N+1))
    # print(ans)

    max_val = max(ans)
    for i in range(1, N+1):
        if ans[i] == max_val:
            print(i, end=' ')

solve()