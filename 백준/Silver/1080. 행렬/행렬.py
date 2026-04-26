import sys
input = sys.stdin.readline

def matrix_same_check(A, B, N):
    for x in range(N):
        if A[x] != B[x]:
            return False
    return True

def solve():
    N, M = map(int, input().split())
    A = [list(map(int, input().rstrip())) for _ in range(N)]
    B = [list(map(int, input().rstrip())) for _ in range(N)]

    if A == B:
        print(0)
        return

    cnt = 0
    for x in range(N-2):
        for y in range(M-2):
            if A[x][y] != B[x][y]:
                for px in range(3):
                    for py in range(3):
                        A[x+px][y+py] = (A[x+px][y+py]+1)%2
                cnt += 1
                if matrix_same_check(A, B, N):
                    print(cnt)
                    return
    print(-1)

solve()