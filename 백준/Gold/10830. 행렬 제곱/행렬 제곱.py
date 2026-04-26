import sys
input = sys.stdin.readline
from collections import defaultdict

# 행렬 곱셈
def mul_mem(N, m1, m2):
    matrix = [[0]*N for _ in range(N)]

    for x in range(N):
        for y in range(N):
            for k in range(N):
                matrix[x][y] += m1[x][k] * m2[k][y]

            matrix[x][y] %= 1000

    return matrix

# 행렬 mem 초기화 (divide and conquer)
def make_mem(N, A, n, mem):
    if n not in mem:
        make_mem(N, A, n//2, mem)
        mem[n] = mul_mem(N, mem[n//2], mem[n//2])

def solve():
    N, B = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(N)]
    mem = defaultdict(list)
    mem[1] = A
    # print(A, mem)

    # B 이하의 가장 큰 2^N 값 찾기
    max_2_power_N = 1
    while max_2_power_N <= B:
        max_2_power_N *= 2
    max_2_power_N //= 2

    # mem 만들기 : A^(2^N)을 저장
    make_mem(N, A, max_2_power_N, mem)
    # print(mem)

    # 단위행렬 초기화
    now_m = [[0]*N for _ in range(N)]
    for x in range(N):
        now_m[x][x] = 1

    # A^B 만들기
    while max_2_power_N > 0:
        if (B // max_2_power_N) >= 1:
            B -= max_2_power_N
            now_m = mul_mem(N, now_m, mem[max_2_power_N])
        max_2_power_N //= 2

    # 출력
    for x in range(N):
        print(*now_m[x])

solve()