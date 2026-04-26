import sys
input = sys.stdin.readline
from collections import defaultdict, deque

N = int(input())
g = defaultdict(list)

for _ in range(N-1):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)
# print(g)

que = deque([1])
visited = [False] * (N+1)
visited[1] = True
parent = [-1] * (N+1)

while que:
    u = que.popleft()
    # print(u)
    for v in g[u]:
        if not visited[v]:
            visited[v] = True
            que.append(v)
            parent[v] = u

print(*parent[2:], sep='\n')