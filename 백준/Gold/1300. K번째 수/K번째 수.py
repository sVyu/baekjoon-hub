def solve():
    N = int(input())
    k = int(input())

    bot, top = 1, N**2
    ans = 0
    while bot <= top:
        mid = (bot+top)//2
        cnt = 0
        for i in range(1, N+1):
            cnt += min(N, (mid//i))

        # print(bot, mid top, cnt)
        if cnt >= k:
            top = mid-1
            ans = mid
        else:
            bot = mid+1

    print(ans)

solve()