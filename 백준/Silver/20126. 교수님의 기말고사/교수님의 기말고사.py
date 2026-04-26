import sys
input = sys.stdin.readline

def solve():
    N, M, S = map(int, input().split())
    xys = [list(map(int, input().split())) for _ in range(N)]
    xys.sort(key=lambda x:(x[0], x[1]))

    now = 0
    for i in range(N):
        if M <= (xys[i][0]-now):
            print(now)
            return
        now = sum(xys[i])

    if M <= (S-now):
        print(now)
        return

    print(-1)

solve()