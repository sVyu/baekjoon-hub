N = int(input())
an = list(map(int, input().split()))
bn = list(map(int, input().split()))

ans = 0
for i in range(N):
    if an[i] > bn[i]:
        ans += an[i]-bn[i]

print(ans)