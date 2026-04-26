import sys
input = sys.stdin.readline
from collections import deque

N, T, W = map(int, input().split())
q = deque([list(map(int, input().split())) for _ in range(N)])
# print(q)

d = dict()
for _ in range(int(input())):
    p, t, c = map(int, input().split())
    d[c] = [p, t]
# print(d)

time = 0
tmp_T = T
tmp_p, tmp_t = q.popleft()

for _ in range(W):
    time += 1
    if time in d:
        q.append(d[time])

    if tmp_T and tmp_t:
        print(tmp_p)
        tmp_T -= 1
        tmp_t -= 1

    if not tmp_T:
        if tmp_t:
            q.append([tmp_p, tmp_t])
        tmp_T = T
        if q:
            tmp_p, tmp_t = q.popleft()

    if not tmp_t:
        tmp_T = T
        if q:
            tmp_p, tmp_t = q.popleft()