N = int(input())
As = list(map(int, input().split()))
Bs = list(map(int, input().split()))
Ks = list(map(float, input().split()))

ans = 0
for i in range(N):
    if Ks[i] >= 1:
        ans += int(As[i]*(Ks[i]*10))//10 - Bs[i]
    else:
        ans += As[i] - int(Bs[i]*(Ks[i]*10))//10

print(ans)