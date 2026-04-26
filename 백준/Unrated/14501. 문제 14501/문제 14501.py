import sys
input = sys.stdin.readline

N = int(input())
consulting_list = [list(map(int, input().split())) for _ in range(N)]
consulting_list.insert(0, 0)
dp_list = [0] * (N+1)
# print(consulting_list)

for idx_1 in range(1, N+1):
    for idx_2 in range(idx_1):
        if idx_2 == consulting_list[idx_1 - idx_2][0] - 1:
            dp_list[idx_1] = max(dp_list[idx_1 - idx_2 -1] + consulting_list[idx_1 - idx_2][1], dp_list[idx_1])
    dp_list[idx_1] = max(dp_list[idx_1-1], dp_list[idx_1])

print(dp_list[N])