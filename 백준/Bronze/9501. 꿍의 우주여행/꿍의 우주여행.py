for _ in range(int(input())):
    N, D = map(int, input().split())
    ans = 0

    for _ in range(N):
        vi, fi, ci = map(int, input().split())
        ans += 1 if (vi * (fi/ci) >= D) else 0
    print(ans)