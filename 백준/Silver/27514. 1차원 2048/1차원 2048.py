from collections import defaultdict

def solve():
    N = int(input())
    nums = list(map(int, input().split()))

    d = defaultdict(int)
    for n in nums:
        d[n] += 1
    # print(d)

    limit = 82
    checks = [0] * limit
    now_val = 1
    for i in range(limit):
        if now_val in d:
            checks[i] = d[now_val]
        now_val *= 2
    # print(checks)

    for i in range(limit-1):
        if checks[i] >= 2:
            checks[i+1] += (checks[i]//2)
            checks[i] %= 2 
    # print(checks)

    for i in range(limit-1, -1, -1):
        if checks[i] != 0:
            print(2**i)
            return

    print(0)

solve()