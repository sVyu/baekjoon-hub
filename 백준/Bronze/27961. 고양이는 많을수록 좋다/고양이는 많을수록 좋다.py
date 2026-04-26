def solve():
    N = int(input())
    if N == 0:
        print(0)
        return

    ans, val = 1, 1
    while val < N:
        val *= 2
        ans += 1
    print(ans)

solve()