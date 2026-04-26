def solve():
    N, K = map(int, input().split())
    ns = list(map(int, input().split()))

    # even_idxs
    eis = [i for i in range(N) if ns[i] % 2 == 0]
    if not eis:
        print(0)
        return

    l, r = 0, 0
    len_eis = len(eis)
    ans = 1
    while l <= r:
        # ((all cnt) - inner even cnt) <= K
        while ((eis[r]-1-eis[l])-(max(0, r-l-1))) <= K:
            r += 1
            if r >= len_eis:
                break
        r -= 1
        ans = max(ans, r-l+1)
        # print("?", l, r, ans)
        if r == len_eis-1:
            break
        l += 1
    print(ans)

solve()