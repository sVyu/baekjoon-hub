import sys
input = sys.stdin.readline

def solve():
    N = int(input())
    lines = sorted([list(map(int, input().split())) for _ in range(N)], key=lambda x:(x[0]))
    INF = int(1e9)

    ans, pre_l, pre_r = 0, -INF, -INF
    for now_l, now_r in lines:
        # 합치기 불가
        if pre_r < now_l:
            ans += pre_r - pre_l
            pre_l, pre_r = now_l, now_r
        # 합치기 가능
        else:
            pre_r = max(pre_r, now_r)

    ans += pre_r - pre_l
    print(ans)

solve()