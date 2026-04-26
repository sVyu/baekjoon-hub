A, B = map(int, input().split())
N = int(input())
ns = [int(input()) for _ in range(N)]

ans = abs(A-B)
for n in ns:
    ans = min(ans, abs(n-B)+1)

print(ans)