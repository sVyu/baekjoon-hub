import sys
input = sys.stdin.readline

N, K = map(int, input().split())
dp_list = [[0] * (K+1) for _ in range(N+1)]

stuff_list = [list(map(int, input().split())) for _ in range(N)]
stuff_list.insert(0, [0, 0])
# print(stuff_list)

for i in range(1, N+1):
    for j in range(1, K+1):
        w, v = stuff_list[i][0], stuff_list[i][1]

        if j < w: dp_list[i][j] = dp_list[i-1][j]
        else: dp_list[i][j] = max(dp_list[i-1][j], dp_list[i-1][j-w] + v)

# for i in range(N+1):
#     print(dp_list[i])
print(dp_list[N][K])