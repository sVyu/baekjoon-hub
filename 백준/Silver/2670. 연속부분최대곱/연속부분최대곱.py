import sys
input = sys.stdin.readline

N = int(input())
n_list = [float(input()) for _ in range(N)]
n_list.insert(0, 0)
dp_list =[0] * (N+1)

for idx in range(1, N+1):
    dp_list[idx] = max(dp_list[idx-1]*n_list[idx], n_list[idx])
# print(dp_list)
print(f'{max(dp_list):.3f}')