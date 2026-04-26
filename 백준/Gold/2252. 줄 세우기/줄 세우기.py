import sys
input = sys.stdin.readline
from collections import defaultdict, deque

def solve():
    N, M = map(int, input().split())

    # cnt, g 초기화
    cnt = [0]*(N+1)
    g = defaultdict(list)
    for _ in range(M):
        A, B = map(int, input().split())
        g[A].append(B)
        cnt[B] += 1

    # q 초기화
    q = deque()
    for v in range(1, N+1):
        if cnt[v] == 0:
            q.append(v)

    # 위상 정렬 수행
    while q:
        v = q.popleft()
        print(v, end=' ')
        for u in g[v]:
            cnt[u] -= 1
            if cnt[u] == 0:
                q.append(u)

solve()