def solve():
    for _ in range(int(input())):
        x, y = map(int, input().split())
        k = y-x

        ans, i, check = 0, 1, False
        while k > 0:
            k -= i
            if check:
                i += 1
            ans += 1
            check = not check

        print(ans)

solve()