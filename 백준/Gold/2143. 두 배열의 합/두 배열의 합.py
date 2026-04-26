def make_new_s(n, ns):
    new_s = [0]*(n*(n+1)//2)
    k = 0
    for i in range(n):
        for j in range(i, n):
            if i == j:
                new_s[k] = ns[i]
            else:
                new_s[k] = new_s[k-1]+ns[j]
            k += 1
    return new_s

def solve():
    T = int(input())
    n, ns = int(input()), list(map(int, input().split()))
    m, ms = int(input()), list(map(int, input().split()))
    # print(ns, ms)

    new_ns, new_ms = make_new_s(n, ns), sorted(make_new_s(m, ms))
    # print(new_ns, new_ms, sep='\n')

    ans, len_new_ms = 0, len(new_ms)
    for nn in new_ns:
        low_bot, low_top = 0, len_new_ms-1
        high_bot, high_top = 0, len_new_ms-1
        low_i, high_i = -1,-1

        while low_bot <= low_top:
            mid = (low_bot+low_top)//2
            if new_ms[mid]+nn >= T:
                low_i = mid
                low_top = mid-1
            else:
                low_bot = mid+1

        while high_bot <= high_top:
            # print("bot, top", high_bot, high_top)
            mid = (high_bot+high_top)//2
            if new_ms[mid]+nn <= T:
                high_i = mid
                high_bot = mid+1
            else:
                high_top = mid-1

        # print("l, h", low_i, high_i)
        if low_i != -1 and high_i != -1 and new_ms[low_i] == new_ms[high_i]:
            ans += (high_i-low_i)+1

    print(ans)

solve()