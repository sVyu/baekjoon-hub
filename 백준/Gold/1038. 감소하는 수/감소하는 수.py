def btr(s, e, max_l, v, N, cnt):
    for i in range(s, e):
        if s != 0:
            # return btr(s-1, i, max_l, now_l+1, 10*v+i, N, cnt)
            ans = btr(s-1, i, max_l, 10*v+i, N, cnt)
            if ans != None:
                return ans
        else:
            cnt[0] += 1
            # print(cnt, 10*v, i)
            if cnt[0] == N:
                return 10*v+i

def solve():
    N = int(input())
    cnt, ans = [-1], -1

    # max_l : 1 ~ 10 (9876543210)
    for max_l in range(1, 11):
        ans = btr(max_l-1, 10, max_l, 0, N, cnt)
        if ans != None:
            break

    print(ans if ans != None else -1)

solve()