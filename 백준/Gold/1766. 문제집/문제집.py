import sys
input = sys.stdin.readline
from collections import defaultdict
from heapq import heappush, heappop

def solve():
    N, M = map(int, input().split())

    cnt = [0]*(N+1)
    g = defaultdict(list)
    for _ in range(M):
        A, B = map(int, input().split())
        g[A].append(B)
        cnt[B] += 1

    heap = []
    for v in range(1, N+1):
        if cnt[v] == 0:
            heappush(heap, v)

    while heap:
        v = heappop(heap)
        print(v, end=' ')

        for u in g[v]:
            cnt[u] -= 1
            if cnt[u] == 0:
                heappush(heap, u)

solve()