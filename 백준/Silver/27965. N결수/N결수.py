N, K = map(int, input().split())

ans, mul = 0, 10
now_val = 0
for n in range(1, N+1):
    if n == mul:
        mul *= 10

    ans = (ans*mul + n) % K
print(ans)