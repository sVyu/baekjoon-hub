import sys
input = sys.stdin.readline

def solve():
    N, L = map(int, input().split())
    plrs = sorted([list(map(int, input().split())) for _ in range(N)])
    # print(plrs)

    ans = 0
    x = -1

    for pl, pr in plrs:
        if x >= pr: continue
        if x > pl: pl = x

        cnt = (pr-pl)//L + (1 if (pr-pl)%L else 0)
        ans += cnt
        x = pl+cnt*L

    print(ans)

solve()