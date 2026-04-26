from collections import defaultdict

def num_dict(ns:list):
    ndict = defaultdict(int)
    # print(nset)

    for n in ns:
        new_ndict = ndict.copy()
        for element_n in ndict:
            new_ndict[element_n+n] += ndict[element_n]
        new_ndict[n] += 1
        ndict = new_ndict

    return ndict

def solve():
    N, S = map(int, input().split())
    ns = list(map(int, input().split()))

    ns1, ns2 = ns[:(N//2)], ns[(N//2):]
    # print(num_dict(ns1))
    # print(num_dict(ns2))

    nd_ns1 = num_dict(ns1)
    nd_ns2 = num_dict(ns2)

    ans = 0
    if S in nd_ns1: ans += nd_ns1[S]
    if S in nd_ns2: ans += nd_ns2[S]

    ns1 = sorted(nd_ns1.items(), key=lambda x:(x[0]))
    ns2 = sorted(nd_ns2.items(), key=lambda x:(x[0]))

    idx1, idx2 = 0, len(ns2)-1
    len_ns1 = len(ns1)

    while idx1 <= (len_ns1-1) and idx2 >= 0:
        if ns1[idx1][0] + ns2[idx2][0] == S:
            ans += ns1[idx1][1] * ns2[idx2][1]
            idx1 += 1
            idx2 -= 1
        elif ns1[idx1][0] + ns2[idx2][0] < S:
            idx1 += 1
        else:
            idx2 -= 1
        # print(idx1, idx2)

    print(ans)

solve()