import sys
input = sys.stdin.readline

N = int(input())
ns = [list(map(int, input().split())) for _ in range(N)]
ans = [0] * N

for i in range(N):
    for j in range(N):
        ans[i] |= ns[i][j]

print(*ans)