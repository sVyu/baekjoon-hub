import sys
input = sys.stdin.readline

n, m = map(int, input().split())

# 행렬 A
num_list = [list(map(int, input().split())) for _ in range(n)]

# 행렬 B 합산
for y in range(n):
    tmp_list = list(map(int, input().split()))
    for x in range(m):
        num_list[y][x] += tmp_list[x]

# 출력
for i in range(n):
    print(*num_list[i])