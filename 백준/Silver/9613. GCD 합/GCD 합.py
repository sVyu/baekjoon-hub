def gcd(a, b):
    while b > 0:
        a, b = b, a%b
    return a

for _ in range(int(input())):
    ns = list(map(int, input().split()))
    N, ns = ns[0], ns[1:]

    ans = 0
    for i in range(N-1):
        for j in range(i+1, N):
            ans += gcd(ns[i], ns[j])
    print(ans)