import sys
input = sys.stdin.readline
from collections import deque

N = int(input())
ns = [0] + list(map(int, input().split()))[::-1]
q = deque()

for n in range(1, N+1):
    if ns[n] == 1:
        q.appendleft(n)
    elif ns[n] == 2:
        for k in [n, q.popleft()]:
            q.appendleft(k)
    else:
        q.append(n)

print(*q)