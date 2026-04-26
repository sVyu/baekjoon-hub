N = int(input())
ns = sorted(list(map(int, input().split())))
mod = int(1e9)+7

pws = [1]*N
for i in range(1, N):
    pws[i] = (pws[i-1]*2) % mod
# print(pws)

ans = 0
for i in range(N):
    ans = (ans + ns[i]*((pws[i]-1)-(pws[N-1-i]-1))) % mod
print(ans)