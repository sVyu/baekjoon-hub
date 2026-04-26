import sys
input = sys.stdin.readline
from collections import defaultdict, deque

def solve():
    N, M, K = map(int, input().split())
    ns = [0]+list(map(int, input().split()))

    conns = [list(map(int, input().split())) for _ in range(M)]
    g = defaultdict(list)
    d = []
    for a, b in conns:
        g[a].append(b)
        g[b].append(a)

    visited = [False]*(N+1)
    for i in range(1, N+1):
        if visited[i]:
            continue

        q = deque([i])
        visited[i] = True
        v_list = [i]
        candy_sum = ns[i]
        while q:
            v = q.popleft()
            for next_v in g[v]:
                if not visited[next_v]:
                    q.append(next_v)
                    visited[next_v] = True
                    v_list.append(next_v)
                    candy_sum += ns[next_v]
        # print(v_list, candy_sum)
        d.append([len(v_list), candy_sum])
    # print(d)

    h = len(d)
    dp = [[0]*K for _ in range(h+1)]
    for x in range(1, h+1):
        for y in range(1, K):
            dp[x][y] = dp[x-1][y]

        cnt = d[x-1][0]
        if cnt >= K:
            continue

        for y in range(cnt, K):
            dp[x][y] = max(dp[x][y], dp[x-1][y-cnt]+d[x-1][1])

    print(dp[h][K-1])

solve()