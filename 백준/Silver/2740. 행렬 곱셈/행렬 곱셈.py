import sys
input = sys.stdin.readline

A_N, A_M = map(int, input().split())
# p_A -> procession_A
p_A = [list(map(int, input().split())) for _ in range(A_N)]
# print(p_A)

B_N, B_M = map(int, input().split())
p_B = [list(map(int, input().split())) for _ in range(B_N)]
# print(p_B)

# p_C = [[0] * A_N for _ in range(B_M)]
p_C = [[0] * B_M for _ in range(A_N)]
for x in range(A_N):
    for y in range(B_M):
        for k in range(A_M):
            p_C[x][y] += p_A[x][k] * p_B[k][y]

for x in range(A_N):
    print(*p_C[x])