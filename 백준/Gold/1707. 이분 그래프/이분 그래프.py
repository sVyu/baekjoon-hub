import sys
input = sys.stdin.readline
from collections import defaultdict, deque

def bfs(g, q, colors):
    while q:
        v, color = q.popleft()
        # print(v, color)
        next_color = (color+1)%2

        for next_v in g[v]:
            if colors[next_v] == -1:
                colors[next_v] = next_color
                q.append([next_v, next_color])
            elif colors[next_v] != next_color:
                return False

    return True

def solve():
    for _ in range(int(input())):
        V, E = map(int, input().split())
        g = defaultdict(list)
        for _ in range(E):
            u, v = map(int, input().split())
            g[u].append(v)
            g[v].append(u)
        # print(g)

        colors = [-1]*(V+1)
        pos = True

        for v in range(1, V+1):
            if colors[v] == -1:
                colors[v] = 0
                if not bfs(g, deque([[v, 0]]), colors):
                    pos = False
                    break

        print("YES") if pos else print("NO")

solve()