import sys
input = sys.stdin.readline

N = int(input())
val_list = [list(map(int, input().split())) for _ in range(N)]
val_list.insert(0, 0)
dp_list = [0] * (N+1)

for idx in range(1, N+1):
    t, p = val_list[idx]
    if idx + t-1 <= N:
        dp_list[idx + t-1] = max(dp_list[idx + t-1], dp_list[idx-1] + p)
    dp_list[idx] = max(dp_list[idx-1], dp_list[idx])
    # print(idx, dp_list)

print(dp_list[N])