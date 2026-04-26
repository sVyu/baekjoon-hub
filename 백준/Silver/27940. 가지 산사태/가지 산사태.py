import sys
input = sys.stdin.readline

def solve():
    _, M, K = map(int, input().split())
    h = K
    for cmd_num in range(M):
        _, ri = list(map(int, input().split()))
        h -= ri
        if h < 0:
            print(cmd_num+1, 1)
            return

    print(-1)

solve()