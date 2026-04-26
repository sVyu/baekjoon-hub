import sys
input = sys.stdin.readline
from collections import deque

N, M, A, B = map(int, input().split())
vals = [0]*(N+1)
INF = int(1e5)+1

for _ in range(M):
    L, R = map(int, input().split())
    vals[L] -= 1
    vals[R+1] += 1
# print(vals)

dp = [INF]*(N+1)
my_val = 0
for i in range(1, N+1):
    my_val += vals[i]
    if my_val < 0:
        dp[i] = -1
# print(dp)

q = deque([[0, 0]])
visited = [False]*(N+1)

while q:
    val, cnt = q.popleft()
    if dp[val] > cnt:
        dp[val] = cnt
        if val+A <= N:
            q.append([val+A, cnt+1])
        if val+B <= N:
            q.append([val+B, cnt+1])

# print(dp)
print(dp[N] if dp[N] != INF else -1)