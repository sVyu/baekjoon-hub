import sys
input = sys.stdin.readline
from collections import defaultdict, deque

def solve():
    N, M = map(int, input().split())
    # ladders = defaultdict(int)
    # snakes = defaultdict(int)
    moves = defaultdict(int)

    for _ in range(N+M):
        x, y = map(int, input().split())
        moves[x] = y

    que = deque()
    que.append([1, 0])
    visited = [False] * (101)
    visited[1] = True

    while que:
        for _ in range(len(que)):
            v, cnt = que.popleft()

            for k in range(1, 7):
                next_v = v+k
                if next_v == 100:
                    print(cnt+1)
                    return

                if not visited[next_v]:
                    visited[next_v] = True

                    if next_v in moves:
                        next_v = moves[next_v]
                        visited[next_v] = True

                    que.append([next_v, cnt+1])

solve()