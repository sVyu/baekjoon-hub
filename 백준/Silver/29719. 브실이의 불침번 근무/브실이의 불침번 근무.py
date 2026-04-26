N, M = map(int, input().split())
mod = int(1e9)+7

A = M
for i in range(N-1):
    A = (A*M)%mod

B = M-1
for i in range(N-1):
    B = (B*(M-1))%mod

print((A-B)%mod)