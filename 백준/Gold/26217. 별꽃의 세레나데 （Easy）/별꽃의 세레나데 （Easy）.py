N = int(input())
n = N

ans = 0
while n > 0:
    ans += (N/n)
    n -= 1
print(ans)