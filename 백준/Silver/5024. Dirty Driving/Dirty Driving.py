n, p = map(int, input().split())
cs = sorted(list(map(int, input().split())))

ans = 0
for i in range(n):
    ans = max(ans, p*(i+1)-cs[i])

print(ans+cs[0])