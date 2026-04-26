T = int(input())
INF = int(1e15)

for _ in range(T):
    sc = int(input())
    tot_exp = sc*(sc+1)//2

    l, r = 0, INF
    ans = -1
    while l <= r:
        mid = (l+r)//2

        # 레벨업에 필요한 경험치보다 현재 경험치가 많은 경우
        # if 2*mid*(mid+1)//2 <= tot_exp:
        if mid*(mid+1) <= tot_exp:
            ans = mid
            l = mid+1
        else:
            r = mid-1
        # print("mid",mid)

    print(ans+1)