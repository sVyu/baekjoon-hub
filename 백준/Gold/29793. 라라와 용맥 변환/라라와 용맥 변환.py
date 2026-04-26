import sys
import itertools
from collections import defaultdict

def solve():
    N, H = map(int, input().split())
    ss = list(input().rstrip())

    if H >= 4:
        if N >= 4:
            print(-1)
        else:
            d = defaultdict(int)
            for s in ss:
                d[s] += 1
            print(max(d.values())-1)
        return

    # H <= 3
    if N == 1:
        print(0)
        return
    if N == 2:
        if H == 1:
            print(0)
            return

        if ss[0] == ss[1]:
            print(1)
        else:
            print(0)
        return

    # N >= 3
    if H == 1:
        print(0)
    elif H == 2:
        cnt = 0
        for i in range(1, N):
            if ss[i] == ss[i-1]:
                cnt += 1
                ss[i] = '_'
        print(cnt)
    elif H == 3:
        if N == 3:
            d = defaultdict(int)
            for s in ss:
                d[s] += 1
            print(max(d.values())-1)
            return

        # N >= 4
        min_cnt = N
        for c in itertools.permutations(['S','R','W'], 3):
            # print(c)

            cnt = 0
            for i in range(N):
                if ss[i] != c[i%3]:
                    cnt += 1
            min_cnt = min(min_cnt, cnt)

        print(min_cnt)

solve()