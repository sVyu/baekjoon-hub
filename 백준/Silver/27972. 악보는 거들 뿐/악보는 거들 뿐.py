def solve():
    M = int(input())
    ms = list(map(int, input().split()))
    # print(ms)

    pre_diff = 0
    ans, cnt = 1, 1
    for i in range(1, M):
        if ms[i] == ms[i-1]:
            continue

        now_diff = (ms[i] - ms[i-1])
        # + + or - - 
        if now_diff * pre_diff > 0:
            cnt += 1
        else:
            pre_diff = now_diff
            cnt = 2
        ans = max(ans, cnt)

    print(ans)

solve()