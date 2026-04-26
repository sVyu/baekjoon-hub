import sys
input = sys.stdin.readline

N, M = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
cols = ['']+[sum([board[x][y] for x in range(N)]) for y in range(M)]
# print(cols)
A = int(input())

sums = [0]*(M+1)
for i in range(1, M+1):
    sums[i] = sums[i-1] + cols[i]
# print(sums)

max_val = -1
for i in range(A, M+1):
    max_val = max(max_val, sums[i]-sums[i-A])
    # print(i, i-A)
print(max_val)