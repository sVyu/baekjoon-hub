def solve():
    C = int(input())
    ns = list(map(int, input().split()))
    checks = [-1]*(C+2)
    checks[1] = 0
    ans = []

    for n in ns:
        if n > C or checks[n] == -1:
            print(-1)
            return

        checks[n+1] = 0
        checks[n] += 1
        ans.append(checks[n])

    print(*ans)

solve()