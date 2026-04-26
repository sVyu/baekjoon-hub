import sys
input = sys.stdin.readline
from collections import defaultdict, deque

for _ in range(int(input())):
    n, d, c = map(int, input().split())

    INF = int(1e12)+1
    time = [INF]*(n+1)

    q = deque([[c, 0]])
    g = defaultdict(list)
    for _ in range(d):
        a, b, s = map(int, input().split())
        g[b].append([a, s])

    while q:
        v, t = q.popleft()
        if time[v] > t:
            time[v] = t
            for a, s in g[v]:
                q.append([a, t+s])

    infected = [i for i in range(n+1) if time[i] != INF]
    print(len(infected), max(time[i] for i in infected))