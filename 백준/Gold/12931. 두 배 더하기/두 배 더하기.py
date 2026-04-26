def cnt_one(n):
    cnts = 0
    for i in range(10):
        cnts += 1 if n & (1<<i) else 0
    return cnts

def cal_max_exp(ns):
    for i in range(9, -1, -1):
        for n in ns:
            if n  & (1 << i):
                return i
    return 0

def solve():
    N = int(input())
    ns = list(map(int, input().split()))
    print(sum([cnt_one(n) for n in ns]) + cal_max_exp(ns))

solve()