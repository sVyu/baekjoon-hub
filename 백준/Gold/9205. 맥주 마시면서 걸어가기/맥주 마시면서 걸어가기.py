import sys
input = sys.stdin.readline
from collections import deque

def dist(l1, l2):
    x1, y1 = l1
    x2, y2 = l2
    return (abs(x1-x2)+abs(y1-y2))

def solve():
    for _ in range(int(input())):
        n = int(input())
        q = deque([list(map(int, input().split()))])
        stores = set(tuple(map(int, input().split())) for _ in range(n))
        goal = list(map(int, input().split()))

        pos = False
        while q:
            x, y = q.popleft()
            if dist([x, y], goal) <= 1000:
                pos = True
                break

            tmp_xy = set()
            for sx, sy in stores:
                if dist([x, y], [sx, sy]) <= 1000:
                    q.append([sx, sy])
                    tmp_xy.add(tuple([sx, sy]))

            for t in tmp_xy:
                stores.remove(t)

        print("happy") if pos else print("sad")

solve()