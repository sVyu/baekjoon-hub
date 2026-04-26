def gcd(a, b):
    while b > 0:
        a, b = b, a%b
    return a

def solve():
    N = int(input())
    ans = int(2e6)
    ns = list(map(int, input().split()))
    ns = [abs(ns[i+1]-ns[i]) for i in range(N-1)]
    ns = [n for n in ns if n]
    if len(ns) == 1:
        print(ns[0])
        return

    for i in range(len(ns)-1):
        ans = min(ans, gcd(ns[i], ns[i+1]))
    print(ans)

solve()