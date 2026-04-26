A, B = map(int, input().split())
K, X = map(int, input().split())

checks = [0]*10001
for i in range(max(K-X, 0), min(K+X, B)+1):
    checks[i] = 1

ans = sum(checks[A:B+1])
print(ans if ans else "IMPOSSIBLE")