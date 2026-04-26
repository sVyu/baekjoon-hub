def base7(ms):
    now, tmp = 0, 1
    for m in ms:
        now += m*tmp
        tmp *= 7
    return now

def solve():
    N = int(input())

    ans = 0
    ms = [0]*30
    while True:
        ans += 1
        ms[0] += 1
        for i in range(29):
            if ms[i] <= 2: break
            ms[i] = 0
            ms[i+1] += 1

        if N == base7(ms):
            print(ans)
            return

solve()