import sys
input = sys.stdin.readline
from collections import defaultdict
from heapq import heappush, heappop

def route_tracking(route, start, now, cnt):
    if now != start:
        route_tracking(route, start, route[now], cnt+1)
    else:
        print(cnt)

    print(now, end = ' ')

def solve():
    n, m = int(input()), int(input())
    g = defaultdict(list)
    for _ in range(m):
        pre, now, val = map(int, input().split())
        g[pre].append([val, pre, now])
    start, finish = map(int, input().split())

    heap = []
    for line in g[start]:
        heappush(heap, line)
    # print(heap)

    INF = int(1e9)
    d = [INF] * (n+1)
    d[start] = 0
    visited = [False] * (n+1)
    visited[start] = True
    route = [-1] * (n+1)

    while heap:
        val, pre, now = heappop(heap)
        if not visited[now]:
            visited[now] = True
            # d[now] = min(d[now], val)
            d[now] = val
            route[now] = pre

            if now == finish:
                break

            for next_val, now, next in g[now]:
                if not visited[next]:
                    heappush(heap, [val + next_val, now, next])

    print(d[finish])
    # print(route)
    route_tracking(route, start, now, 1)

solve()