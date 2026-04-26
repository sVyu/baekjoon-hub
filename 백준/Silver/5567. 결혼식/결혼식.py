import sys
input = sys.stdin.readline
from collections import defaultdict, deque

def solve():
    n = int(input())
    g = defaultdict(list)
    
    for _ in range(int(input())):
        a, b = map(int, input().split())
        g[a].append(b)
        g[b].append(a)

    ans = 0
    visited = [False]*(n+1)
    visited[1] = True
    q = deque([1])

    for _ in range(2):
        for _ in range(len(q)):
            v = q.popleft()
            for u in g[v]:
                if not visited[u]:
                    ans += 1
                    visited[u] = True
                    q.append(u)

    print(ans)

solve()