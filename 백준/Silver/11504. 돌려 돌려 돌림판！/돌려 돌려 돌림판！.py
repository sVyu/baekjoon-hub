import sys
input = sys.stdin.readline

for _ in range(int(input())):
    N, M = map(int, input().split())
    X = int(''.join(list(input().split())))
    Y = int(''.join(list(input().split())))
    ns = list(input().split())

    ns = ns+ns
    ans = 0
    for i in range(N):
        n = int(''.join(ns[i:i+M]))
        if X <= n <= Y:
            ans += 1
    print(ans)