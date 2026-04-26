import sys
input = sys.stdin.readline
from collections import defaultdict

for _ in range(int(input())):
    d = defaultdict(int)
    xys = [list(map(int, input().split())) for _ in range(4)]
    for i in range(3):
        for j in range(i+1, 4):
            x1, y1 = xys[i]
            x2, y2 = xys[j]
            d[(x2-x1)**2+(y2-y1)**2] += 1

    print(1 if len(d) == 2 else 0)