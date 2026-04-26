def rot(A, N):
    C = [[0]*N for _ in range(N)]
    for x in range(N):
        for y in range(x+1):
            C[N-1-x+y][N-1-x] = A[x][y]
    return C

# inversion
def inv(A, N):
    C = [[0]*N for _ in range(N)]
    for x in range(N):
        l, r = 0, x
        while l <= r:
            C[x][l], C[x][r] = A[x][r], A[x][l]
            l += 1; r -= 1
    return C

# count
def cnt(A, B, N):
    n = 0
    for x in range(N):
        for y in range(x+1):
            n += 1 if A[x][y] != B[x][y] else 0
    return n

def solve():
    N = int(input())
    A = [[] for _ in range(N)]
    B = [[] for _ in range(N)]

    for x in range(N):
        A[x] = list(map(int, input().split()))
    for x in range(N):
        B[x] = list(map(int, input().split()))

    ans = N*(N+1)//2
    for G in [A, inv(A, N)]:
        RG = rot(G, N)
        for T in [G, RG, rot(RG, N)]:
            ans = min(ans, cnt(T, B, N))

    print(ans)

solve()