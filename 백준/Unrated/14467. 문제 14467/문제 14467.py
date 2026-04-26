import sys
input = sys.stdin.readline

N, ans = int(input()), 0
vals = [-1]*(N+1)
for _ in range(N):
    n, val = map(int, input().split())
    if vals[n] == -1:
        vals[n] = val
        continue

    if vals[n] != val:
        vals[n] = val
        ans += 1

print(ans)